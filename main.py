from datetime import date
from fastapi import Depends, FastAPI, Form, HTTPException, Request, status
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from database import Base, engine
from dependencies import get_db
from model import Booking, Customer, Destination, Itinerary, Package, Payment

Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory="templates")
app = FastAPI()

MODULES = ["destinations", "packages", "customers", "bookings", "itineraries", "payments"]


class DestinationCreate(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    country: str = Field(min_length=2, max_length=120)
    description: str = Field(min_length=5, max_length=10000)


class PackageCreate(BaseModel):
    title: str = Field(min_length=2, max_length=255)
    duration_days: int = Field(ge=1, le=365)
    price: float = Field(ge=0)
    destination_id: int
    description: str = Field(min_length=5, max_length=10000)


class CustomerCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=255)
    email: str = Field(min_length=3, max_length=255)
    phone: str = Field(min_length=3, max_length=50)
    notes: str = Field(min_length=2, max_length=10000)


class ItineraryCreate(BaseModel):
    package_id: int
    day_number: int = Field(ge=1, le=365)
    title: str = Field(min_length=2, max_length=255)
    schedule_time: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=5, max_length=10000)


class BookingCreate(BaseModel):
    customer_id: int
    package_id: int
    travel_date: date
    travelers_count: int = Field(ge=1, le=200)
    status: str = Field(min_length=2, max_length=50)
    notes: str = Field(min_length=2, max_length=10000)


class PaymentCreate(BaseModel):
    booking_id: int
    amount: float = Field(ge=0)
    method: str = Field(min_length=2, max_length=100)
    status: str = Field(min_length=2, max_length=50)
    reference_note: str = Field(min_length=2, max_length=10000)


def _validate_module(module: str):
    if module not in MODULES:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Module not found")


def _get_or_404(db: Session, model_cls, item_id: int, label: str):
    item = db.query(model_cls).filter(model_cls.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{label} not found")
    return item


@app.get("/")
def home(req: Request, tab: str = "destinations", db: Session = Depends(get_db)):
    active_tab = tab if tab in MODULES else "destinations"
    return templates.TemplateResponse(
        request=req,
        name="home.html",
        context={
            "active_tab": active_tab,
            "destinations": db.query(Destination).all(),
            "packages": db.query(Package).all(),
            "customers": db.query(Customer).all(),
            "bookings": db.query(Booking).all(),
            "itineraries": db.query(Itinerary).all(),
            "payments": db.query(Payment).all(),
        },
    )


# --- Destinations ---
@app.post("/destinations/add")
def add_destination(
    name: str = Form(),
    country: str = Form(),
    description: str = Form(),
    db: Session = Depends(get_db),
):
    data = DestinationCreate(name=name, country=country, description=description)
    db.add(Destination(name=data.name, country=data.country, description=data.description))
    db.commit()
    return RedirectResponse(url="/?tab=destinations", status_code=303)


@app.post("/destinations/edit/{item_id}")
def update_destination(
    item_id: int,
    name: str = Form(),
    country: str = Form(),
    description: str = Form(),
    db: Session = Depends(get_db),
):
    item = _get_or_404(db, Destination, item_id, "Destination")
    data = DestinationCreate(name=name, country=country, description=description)
    item.name = data.name
    item.country = data.country
    item.description = data.description
    db.commit()
    return RedirectResponse(url="/?tab=destinations", status_code=303)


@app.post("/destinations/delete/{item_id}")
def delete_destination(item_id: int, db: Session = Depends(get_db)):
    item = _get_or_404(db, Destination, item_id, "Destination")
    db.delete(item)
    db.commit()
    return RedirectResponse(url="/?tab=destinations", status_code=303)


# --- Packages ---
@app.post("/packages/add")
def add_package(
    title: str = Form(),
    duration_days: int = Form(),
    price: float = Form(),
    destination_id: int = Form(),
    description: str = Form(),
    db: Session = Depends(get_db),
):
    _get_or_404(db, Destination, destination_id, "Destination")
    data = PackageCreate(
        title=title,
        duration_days=duration_days,
        price=price,
        destination_id=destination_id,
        description=description,
    )
    db.add(Package(**data.model_dump()))
    db.commit()
    return RedirectResponse(url="/?tab=packages", status_code=303)


@app.post("/packages/edit/{item_id}")
def update_package(
    item_id: int,
    title: str = Form(),
    duration_days: int = Form(),
    price: float = Form(),
    destination_id: int = Form(),
    description: str = Form(),
    db: Session = Depends(get_db),
):
    item = _get_or_404(db, Package, item_id, "Package")
    _get_or_404(db, Destination, destination_id, "Destination")
    data = PackageCreate(
        title=title,
        duration_days=duration_days,
        price=price,
        destination_id=destination_id,
        description=description,
    )
    for key, val in data.model_dump().items():
        setattr(item, key, val)
    db.commit()
    return RedirectResponse(url="/?tab=packages", status_code=303)


@app.post("/packages/delete/{item_id}")
def delete_package(item_id: int, db: Session = Depends(get_db)):
    item = _get_or_404(db, Package, item_id, "Package")
    db.delete(item)
    db.commit()
    return RedirectResponse(url="/?tab=packages", status_code=303)


# --- Customers ---
@app.post("/customers/add")
def add_customer(
    full_name: str = Form(),
    email: str = Form(),
    phone: str = Form(),
    notes: str = Form(),
    db: Session = Depends(get_db),
):
    data = CustomerCreate(full_name=full_name, email=email, phone=phone, notes=notes)
    db.add(Customer(**data.model_dump()))
    db.commit()
    return RedirectResponse(url="/?tab=customers", status_code=303)


@app.post("/customers/edit/{item_id}")
def update_customer(
    item_id: int,
    full_name: str = Form(),
    email: str = Form(),
    phone: str = Form(),
    notes: str = Form(),
    db: Session = Depends(get_db),
):
    item = _get_or_404(db, Customer, item_id, "Customer")
    data = CustomerCreate(full_name=full_name, email=email, phone=phone, notes=notes)
    for key, val in data.model_dump().items():
        setattr(item, key, val)
    db.commit()
    return RedirectResponse(url="/?tab=customers", status_code=303)


@app.post("/customers/delete/{item_id}")
def delete_customer(item_id: int, db: Session = Depends(get_db)):
    item = _get_or_404(db, Customer, item_id, "Customer")
    db.delete(item)
    db.commit()
    return RedirectResponse(url="/?tab=customers", status_code=303)


# --- Itineraries (Travel Schedules) ---
@app.post("/itineraries/add")
def add_itinerary(
    package_id: int = Form(),
    day_number: int = Form(),
    title: str = Form(),
    schedule_time: str = Form(),
    description: str = Form(),
    db: Session = Depends(get_db),
):
    _get_or_404(db, Package, package_id, "Package")
    data = ItineraryCreate(
        package_id=package_id,
        day_number=day_number,
        title=title,
        schedule_time=schedule_time,
        description=description,
    )
    db.add(Itinerary(**data.model_dump()))
    db.commit()
    return RedirectResponse(url="/?tab=itineraries", status_code=303)


@app.post("/itineraries/edit/{item_id}")
def update_itinerary(
    item_id: int,
    package_id: int = Form(),
    day_number: int = Form(),
    title: str = Form(),
    schedule_time: str = Form(),
    description: str = Form(),
    db: Session = Depends(get_db),
):
    item = _get_or_404(db, Itinerary, item_id, "Itinerary")
    _get_or_404(db, Package, package_id, "Package")
    data = ItineraryCreate(
        package_id=package_id,
        day_number=day_number,
        title=title,
        schedule_time=schedule_time,
        description=description,
    )
    for key, val in data.model_dump().items():
        setattr(item, key, val)
    db.commit()
    return RedirectResponse(url="/?tab=itineraries", status_code=303)


@app.post("/itineraries/delete/{item_id}")
def delete_itinerary(item_id: int, db: Session = Depends(get_db)):
    item = _get_or_404(db, Itinerary, item_id, "Itinerary")
    db.delete(item)
    db.commit()
    return RedirectResponse(url="/?tab=itineraries", status_code=303)


# --- Bookings ---
@app.post("/bookings/add")
def add_booking(
    customer_id: int = Form(),
    package_id: int = Form(),
    travel_date: date = Form(),
    travelers_count: int = Form(),
    status: str = Form(),
    notes: str = Form(),
    db: Session = Depends(get_db),
):
    _get_or_404(db, Customer, customer_id, "Customer")
    _get_or_404(db, Package, package_id, "Package")
    data = BookingCreate(
        customer_id=customer_id,
        package_id=package_id,
        travel_date=travel_date,
        travelers_count=travelers_count,
        status=status,
        notes=notes,
    )
    db.add(Booking(**data.model_dump()))
    db.commit()
    return RedirectResponse(url="/?tab=bookings", status_code=303)


@app.post("/bookings/edit/{item_id}")
def update_booking(
    item_id: int,
    customer_id: int = Form(),
    package_id: int = Form(),
    travel_date: date = Form(),
    travelers_count: int = Form(),
    status: str = Form(),
    notes: str = Form(),
    db: Session = Depends(get_db),
):
    item = _get_or_404(db, Booking, item_id, "Booking")
    _get_or_404(db, Customer, customer_id, "Customer")
    _get_or_404(db, Package, package_id, "Package")
    data = BookingCreate(
        customer_id=customer_id,
        package_id=package_id,
        travel_date=travel_date,
        travelers_count=travelers_count,
        status=status,
        notes=notes,
    )
    for key, val in data.model_dump().items():
        setattr(item, key, val)
    db.commit()
    return RedirectResponse(url="/?tab=bookings", status_code=303)


@app.post("/bookings/delete/{item_id}")
def delete_booking(item_id: int, db: Session = Depends(get_db)):
    item = _get_or_404(db, Booking, item_id, "Booking")
    db.delete(item)
    db.commit()
    return RedirectResponse(url="/?tab=bookings", status_code=303)


# --- Payments ---
@app.post("/payments/add")
def add_payment(
    booking_id: int = Form(),
    amount: float = Form(),
    method: str = Form(),
    status: str = Form(),
    reference_note: str = Form(),
    db: Session = Depends(get_db),
):
    _get_or_404(db, Booking, booking_id, "Booking")
    data = PaymentCreate(
        booking_id=booking_id,
        amount=amount,
        method=method,
        status=status,
        reference_note=reference_note,
    )
    db.add(Payment(**data.model_dump()))
    db.commit()
    return RedirectResponse(url="/?tab=payments", status_code=303)


@app.post("/payments/edit/{item_id}")
def update_payment(
    item_id: int,
    booking_id: int = Form(),
    amount: float = Form(),
    method: str = Form(),
    status: str = Form(),
    reference_note: str = Form(),
    db: Session = Depends(get_db),
):
    item = _get_or_404(db, Payment, item_id, "Payment")
    _get_or_404(db, Booking, booking_id, "Booking")
    data = PaymentCreate(
        booking_id=booking_id,
        amount=amount,
        method=method,
        status=status,
        reference_note=reference_note,
    )
    for key, val in data.model_dump().items():
        setattr(item, key, val)
    db.commit()
    return RedirectResponse(url="/?tab=payments", status_code=303)


@app.post("/payments/delete/{item_id}")
def delete_payment(item_id: int, db: Session = Depends(get_db)):
    item = _get_or_404(db, Payment, item_id, "Payment")
    db.delete(item)
    db.commit()
    return RedirectResponse(url="/?tab=payments", status_code=303)


# --- Shared Single & Edit Views ---
MODEL_MAP = {
    "destinations": (Destination, "Destination"),
    "packages": (Package, "Package"),
    "customers": (Customer, "Customer"),
    "bookings": (Booking, "Booking"),
    "itineraries": (Itinerary, "Itinerary"),
    "payments": (Payment, "Payment"),
}


@app.get("/single/{module}/{item_id}")
def single_item(req: Request, module: str, item_id: int, db: Session = Depends(get_db)):
    _validate_module(module)
    model_cls, label = MODEL_MAP[module]
    item = _get_or_404(db, model_cls, item_id, label)
    return templates.TemplateResponse(
        request=req,
        name="single-item.html",
        context={"module": module, "label": label, "item": item},
    )


@app.get("/edit/{module}/{item_id}")
def edit_item(req: Request, module: str, item_id: int, db: Session = Depends(get_db)):
    _validate_module(module)
    model_cls, label = MODEL_MAP[module]
    item = _get_or_404(db, model_cls, item_id, label)
    return templates.TemplateResponse(
        request=req,
        name="edit-item.html",
        context={
            "module": module,
            "label": label,
            "item": item,
            "destinations": db.query(Destination).all(),
            "packages": db.query(Package).all(),
            "customers": db.query(Customer).all(),
            "bookings": db.query(Booking).all(),
        },
    )