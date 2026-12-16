"""Owner-scoped queries: IDs alone are not authorization."""
from sqlalchemy import select
from .models import Task, User

def find_user(db, username):
    return db.scalar(select(User).where(User.username == username))

def find_task(db, owner, task_id):
    return db.scalar(select(Task).where(Task.id == task_id, Task.owner_id == owner))

def list_tasks(db, owner, after, limit, done):
    query = select(Task).where(Task.owner_id == owner, Task.id > after)
    if done is not None:
        query = query.where(Task.done == done)
    return list(db.scalars(query.order_by(Task.id).limit(limit)))
