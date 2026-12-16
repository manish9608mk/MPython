"""Application factory: explicit settings, isolated sessions and routers."""
import logging
import os
from contextlib import asynccontextmanager
from uuid import uuid4

import jwt
from fastapi import APIRouter, Depends, FastAPI, HTTPException, Query, Request, Response
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import create_engine, event
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from . import repository, service
from .models import Base, User
from .schemas import Registration, TaskCreate, TaskOut, TaskReplace, TokenOut, UserOut
from .security import issue_token, passwords, token_subject

logger = logging.getLogger(__name__)

def create_app(database_url: str, secret: str, *, initialize: bool = False):
    if len(secret.encode("utf-8")) < 32:
        raise ValueError("Supply a random signing secret of at least 32 bytes")
    sqlite = make_url(database_url).get_backend_name() == "sqlite"
    engine = create_engine(database_url, connect_args={"check_same_thread":False} if sqlite else {})
    if sqlite:
        @event.listens_for(engine, "connect")
        def enable_fk(connection, _):
            connection.execute("PRAGMA foreign_keys=ON")
    sessions = sessionmaker(engine, expire_on_commit=False)
    dummy_hash = passwords.hash("dummy-password-not-a-user")

    @asynccontextmanager
    async def lifespan(_app):
        try:
            if initialize:
                Base.metadata.create_all(engine)
            yield
        finally:
            engine.dispose()

    app = FastAPI(title="MPython Task API", lifespan=lifespan)
    router = APIRouter(prefix="/api/v1")
    bearer = HTTPBearer(auto_error=False)

    def session():
        with sessions() as db:
            yield db

    def unauthorized():
        return HTTPException(401, "Invalid credentials", headers={"WWW-Authenticate":"Bearer"})

    def current_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
                     db=Depends(session)):
        if credentials is None:
            raise unauthorized()
        try:
            user_id = token_subject(credentials.credentials, secret)
        except jwt.InvalidTokenError:
            raise unauthorized() from None
        user = db.get(User, user_id)
        if user is None:
            raise unauthorized()
        return user

    @app.middleware("http")
    async def request_id(request: Request, call_next):
        request_id = uuid4().hex
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        logger.info("%s %s %s", request.method, response.status_code, request_id)
        return response

    @app.exception_handler(service.Conflict)
    async def conflict(_request: Request, _error: service.Conflict):
        return JSONResponse(status_code=409, content={"detail":"Duplicate record"})

    @app.exception_handler(RequestValidationError)
    async def invalid_request(_request: Request, error: RequestValidationError):
        # Default errors may contain raw input, including a password.
        # Return locations and error codes only; never echo input/ctx.
        detail = [{"loc":list(item["loc"]),"type":item["type"]} for item in error.errors()]
        return JSONResponse(status_code=422,content={"detail":detail})

    @app.get("/health")
    def health():
        # Liveness only; this endpoint does not claim database readiness.
        return {"status":"ok"}

    @router.post("/users", response_model=UserOut, status_code=201)
    def register(data: Registration, db=Depends(session)):
        return service.register(db, data.username.lower(), data.password)

    @router.post("/login", response_model=TokenOut)
    def login(data: Registration, db=Depends(session)):
        user = repository.find_user(db, data.username.lower())
        valid = passwords.verify(data.password, user.password_hash if user else dummy_hash)
        if not valid or user is None:
            raise unauthorized()
        return TokenOut(access_token=issue_token(user.id, secret))

    @router.get("/tasks", response_model=list[TaskOut])
    def tasks(after: int=Query(0,ge=0), limit: int=Query(20,ge=1,le=100),
              done: bool | None=None, user=Depends(current_user), db=Depends(session)):
        return repository.list_tasks(db,user.id,after,limit,done)

    @router.post("/tasks", response_model=TaskOut, status_code=201)
    def create(data: TaskCreate, user=Depends(current_user), db=Depends(session)):
        return service.create_task(db,user.id,data.title)

    def require_task(db, user, task_id):
        task = repository.find_task(db,user.id,task_id)
        if task is None:
            raise HTTPException(404,"Task not found")
        return task

    @router.get("/tasks/{task_id}", response_model=TaskOut)
    def detail(task_id: int,user=Depends(current_user),db=Depends(session)):
        return require_task(db,user,task_id)

    @router.put("/tasks/{task_id}", response_model=TaskOut)
    def replace(task_id: int,data: TaskReplace,user=Depends(current_user),db=Depends(session)):
        return service.replace_task(db,require_task(db,user,task_id),data.title,data.done)

    @router.delete("/tasks/{task_id}", status_code=204)
    def delete(task_id: int,user=Depends(current_user),db=Depends(session)):
        db.delete(require_task(db,user,task_id))
        db.commit()
        return Response(status_code=204)

    app.include_router(router)
    return app

def from_env():
    return create_app(os.environ["MPYTHON_DATABASE_URL"], os.environ["MPYTHON_SIGNING_SECRET"])
