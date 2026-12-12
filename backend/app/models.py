from sqlalchemy import Column, Integer, String, DateTime, func
from app.database import Base
class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    razorpay_order_id = Column(
        String(100), unique=True, nullable=False
    )
    razorpay_payment_id = Column(
        String(100), unique=True, nullable=True
    )
    amount = Column(Integer, nullable=False, default=900)

    currency = Column(String(3), nullable=False, default="INR")

    status = Column(String(20), nullable=False, default="created")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    paid_at = Column(DateTime(timezone=True), nullable=True)