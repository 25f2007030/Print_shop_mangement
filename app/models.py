from app import db
from datetime import datetime, timezone


class Customers(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(100), nullable=False)
    phone=db.Column(db.String(20))
    created_at=db.Column(db.DateTime, default=db.func.current_timestamp())


class Services(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(100), nullable=False)
    category=db.Column(db.String(50), nullable=False)
    pricing_type=db.Column(db.String(20), nullable=False)
    price=db.Column(db.Float, nullable=False)
    is_active=db.Column(db.Boolean, default=True)
    created_at=db.Column(db.DateTime, default=db.func.current_timestamp())

class Bill(db.Model):
    __tablename__ = "bills"

    id = db.Column(db.Integer, primary_key=True)

    bill_number = db.Column(
        db.String(30),
        unique=True,
        nullable=False
    )

    customer_id = db.Column(
        db.Integer,
        db.ForeignKey("customers.id")
    )

    customer_name = db.Column(
        db.String(100),
        nullable=False
    )

    customer_phone = db.Column(db.String(15))

    bill_date = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    subtotal_paise = db.Column(db.Integer, nullable=False)
    discount_paise = db.Column(db.Integer, default=0)
    grand_total_paise = db.Column(db.Integer, nullable=False)

    notes = db.Column(db.Text)
    status = db.Column(db.String(20), default="Active")



class BillItem(db.Model):
    __tablename__ = "bill_items"

    id = db.Column(db.Integer, primary_key=True)

    bill_id = db.Column(
        db.Integer,
        db.ForeignKey("bills.id"),
        nullable=False
    )

    service_id = db.Column(
        db.Integer,
        db.ForeignKey("services.id")
    )

    description = db.Column(
        db.String(200),
        nullable=False
    )

    quantity = db.Column(db.Integer, nullable=False)

    unit_price_paise = db.Column(
        db.Integer,
        nullable=False
    )

    amount_paise = db.Column(
        db.Integer,
        nullable=False
    )

    item_type = db.Column(
        db.String(30),
        default="Normal"
    )




class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.Integer, primary_key=True)

    bill_id = db.Column(
        db.Integer,
        db.ForeignKey("bills.id"),
        nullable=False
    )

    amount_paise = db.Column(
        db.Integer,
        nullable=False
    )

    payment_method = db.Column(
        db.String(20),
        nullable=False
    )

    payment_date = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    notes = db.Column(db.String(200))





class Job(db.Model):
    __tablename__ = "jobs"

    id = db.Column(db.Integer, primary_key=True)

    bill_item_id = db.Column(
        db.Integer,
        db.ForeignKey("bill_items.id"),
        nullable=False,
        unique=True
    )

    job_status = db.Column(
        db.String(20),
        default="Pending"
    )

    received_date = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    expected_date = db.Column(db.DateTime)
    completed_date = db.Column(db.DateTime)
    delivered_date = db.Column(db.DateTime)

    notes = db.Column(db.Text)




class Expense(db.Model):
    __tablename__ = "expenses"

    id = db.Column(db.Integer, primary_key=True)

    category = db.Column(
        db.String(50),
        nullable=False
    )

    description = db.Column(db.String(200))

    amount_paise = db.Column(
        db.Integer,
        nullable=False
    )

    expense_date = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    payment_method = db.Column(db.String(20))
    notes = db.Column(db.Text)




class Setting(db.Model):
    __tablename__ = "settings"

    id = db.Column(db.Integer, primary_key=True)

    shop_name = db.Column(db.String(150))
    shop_address = db.Column(db.Text)
    shop_phone = db.Column(db.String(15))

    upi_id = db.Column(db.String(100))
    upi_qr_path = db.Column(db.String(255))

    receipt_footer = db.Column(db.String(200))