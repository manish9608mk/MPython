"""Business operations and transaction boundaries."""
from sqlalchemy.exc import IntegrityError
from .models import Task, User
from .security import passwords

class Conflict(Exception):
    pass

def save(db, value):
    db.add(value)
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        raise Conflict("A record with that name already exists") from error
    db.refresh(value)
    return value

def register(db, username, password):
    return save(db, User(username=username, password_hash=passwords.hash(password)))

def create_task(db, owner, title):
    return save(db, Task(owner_id=owner, title=title, done=False))

def replace_task(db, task, title, done):
    task.title, task.done = title, done
    return save(db, task)
