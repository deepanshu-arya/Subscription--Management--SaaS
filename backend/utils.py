from datetime import date
from database import SessionLocal
import models

def check_due_payments():
    db = SessionLocal()
    today = date.today()

    subs = db.query(models.Subscription).filter(models.Subscription.next_payment == today).all()

    reminders = []
    for sub in subs:
        reminders.append(f"Reminder: Customer {sub.customer_id} payment due!")

    return reminders