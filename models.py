from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ParkingLots(Base):
    __tablename__ = 'parking_lots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    owner_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    total_capacity = Column(Integer, primary_key=False )
    geo_location = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class RateCards(Base):
    __tablename__ = 'rate_cards'
    id = Column(Integer, primary_key=True, autoincrement=True )
    lot_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    base_rate = Column(Float, primary_key=False )
    hourly_rate = Column(Float, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    rules_json = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    license_plate = Column(String, primary_key=False )
    make = Column(String, primary_key=False )
    model = Column(String, primary_key=False )
    color = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Floors(Base):
    __tablename__ = 'floors'
    id = Column(Integer, primary_key=True, autoincrement=True )
    lot_id = Column(Integer, primary_key=False )
    level_name = Column(String, primary_key=False )
    floor_capacity = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ParkingSpots(Base):
    __tablename__ = 'parking_spots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    floor_id = Column(Integer, primary_key=False )
    spot_number = Column(String, primary_key=False )
    type = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    sensor_id = Column(String, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Tickets(Base):
    __tablename__ = 'tickets'
    id = Column(Integer, primary_key=True, autoincrement=True )
    lot_id = Column(Integer, primary_key=False )
    vehicle_id = Column(Integer, primary_key=False )
    spot_id = Column(Integer, primary_key=False )
    entry_time = Column(DateTime, primary_key=False )
    exit_time = Column(DateTime, primary_key=False )
    status = Column(String, primary_key=False )
    final_fee = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Transactions(Base):
    __tablename__ = 'transactions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    ticket_id = Column(Integer, primary_key=False )
    amount = Column(Float, primary_key=False )
    payment_method = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    transaction_ref = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


