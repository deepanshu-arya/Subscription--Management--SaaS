from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import models, schemas
from auth import hash_password, verify_password, create_token
from utils import check_due_payments
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- AUTH ----------------

@app.post("/signup")
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    hashed = hash_password(user.password)
    new_user = models.User(email=user.email, password=hashed)
    db.add(new_user)
    db.commit()
    return {"message": "User created"}

@app.post("/login")
def login(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    if not db_user or not verify_password(user.password, db_user.password):
        return {"error": "Invalid credentials"}

    token = create_token({"user_id": db_user.id})
    return {"token": token}

# ---------------- CUSTOMERS ----------------

@app.post("/customers")
def add_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
    new_customer = models.Customer(**customer.dict())
    db.add(new_customer)
    db.commit()
    return {"message": "Customer added"}

@app.get("/customers")
def get_customers(db: Session = Depends(get_db)):
    return db.query(models.Customer).all()

# ---------------- SUBSCRIPTIONS ----------------

@app.post("/subscriptions")
def add_subscription(sub: schemas.SubscriptionCreate, db: Session = Depends(get_db)):
    new_sub = models.Subscription(**sub.dict())
    db.add(new_sub)
    db.commit()
    return {"message": "Subscription added"}

# ---------------- PAYMENTS ----------------

@app.post("/payments")
def add_payment(pay: schemas.PaymentCreate, db: Session = Depends(get_db)):
    new_payment = models.Payment(**pay.dict())
    db.add(new_payment)
    db.commit()
    return {"message": "Payment recorded"}

# ---------------- DASHBOARD ----------------

@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    customers = db.query(models.Customer).count()
    revenue = sum([p.amount for p in db.query(models.Payment).all()])

    return {
        "total_customers": customers,
        "total_revenue": revenue
    }

# ---------------- REMINDERS ----------------

@app.get("/reminders")
def reminders():
    return check_due_payments()