from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from database import Base


class Destination(Base):
    __tablename__ = "destinations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    country = Column(String(120), nullable=False)
    description = Column(Text, nullable=False)

    packages = relationship("Package", back_populates="destination", cascade="all, delete-orphan")


class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    duration_days = Column(Integer, nullable=False, default=3)
    price = Column(Float, nullable=False)
    description = Column(Text, nullable=False)
    destination_id = Column(Integer, ForeignKey("destinations.id", ondelete="CASCADE"), nullable=False)

    destination = relationship("Destination", back_populates="packages")
    itineraries = relationship("Itinerary", back_populates="package", cascade="all, delete-orphan")
    bookings = relationship("Booking", back_populates="package", cascade="all, delete-orphan")


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(50), nullable=False)
    notes = Column(Text, nullable=False)

    bookings = relationship("Booking", back_populates="customer", cascade="all, delete-orphan")


class Itinerary(Base):
    __tablename__ = "itineraries"

    id = Column(Integer, primary_key=True, index=True)
    day_number = Column(Integer, nullable=False, default=1)
    title = Column(String(255), nullable=False)
    schedule_time = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    package_id = Column(Integer, ForeignKey("packages.id", ondelete="CASCADE"), nullable=False)

    package = relationship("Package", back_populates="itineraries")


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    travel_date = Column(Date, nullable=False)
    travelers_count = Column(Integer, nullable=False, default=1)
    status = Column(String(50), nullable=False, default="Confirmed")
    notes = Column(Text, nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.id", ondelete="CASCADE"), nullable=False)
    package_id = Column(Integer, ForeignKey("packages.id", ondelete="CASCADE"), nullable=False)

    customer = relationship("Customer", back_populates="bookings")
    package = relationship("Package", back_populates="bookings")
    payments = relationship("Payment", back_populates="booking", cascade="all, delete-orphan")


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    method = Column(String(100), nullable=False)
    status = Column(String(50), nullable=False, default="Paid")
    reference_note = Column(Text, nullable=False)
    booking_id = Column(Integer, ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False)

    booking = relationship("Booking", back_populates="payments")