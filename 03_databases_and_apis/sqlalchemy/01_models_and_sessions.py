"""SQLAlchemy 2.x ORM: mappings, sessions and unit of work.

Engine manages connectivity/dialect; Session tracks ORM objects and
transaction state. flush sends pending SQL; commit finishes the
transaction. rollback is needed after a failed flush before reuse.
create_all is convenient for a fresh demo, not a migration engine.
This lab uses in-memory SQLite (not a live PostgreSQL server).
"""
from sqlalchemy import ForeignKey, String, create_engine, event, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session, selectinload

class Base(DeclarativeBase):
    pass

class Customer(Base):
    __tablename__ = "customer"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True)
    orders: Mapped[list["Order"]] = relationship(back_populates="customer")

class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customer.id"))
    total_cents: Mapped[int]
    customer: Mapped[Customer] = relationship(back_populates="orders")

def main():
    engine = create_engine("sqlite+pysqlite:///:memory:")
    @event.listens_for(engine, "connect")
    def enable_fk(connection, _):
        connection.execute("PRAGMA foreign_keys=ON")
    try:
        Base.metadata.create_all(engine)
        with Session(engine) as session, session.begin():
            customer = Customer(name="Asha", orders=[Order(total_cents=500),Order(total_cents=700)])
            session.add(customer)
            session.flush()
            assert customer.id is not None
        with Session(engine) as session:
            result = session.scalars(select(Customer).options(selectinload(Customer.orders))).one()
            assert sum(order.total_cents for order in result.orders) == 1200
            # Eager selectin loading avoids a per-parent lazy query pattern.
            try:
                session.add(Customer(name="Asha"))
                session.flush()
            except IntegrityError:
                session.rollback()
            else:
                raise AssertionError("unique violation not enforced")
            assert session.scalars(select(Customer.name)).all() == ["Asha"]
        print("SQLAlchemy ORM checks passed")
    finally:
        engine.dispose()

if __name__ == "__main__":
    main()
