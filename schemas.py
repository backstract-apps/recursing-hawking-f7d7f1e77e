from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    phone: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    phone: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[int]=None
    geo_location: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadParkingLots(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[int]=None
    geo_location: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RateCards(BaseModel):
    lot_id: Optional[int]=None
    name: Optional[str]=None
    base_rate: Optional[float]=None
    hourly_rate: Optional[float]=None
    is_default: Optional[int]=None
    rules_json: Optional[str]=None
    created_at: Optional[Any]=None


class ReadRateCards(BaseModel):
    lot_id: Optional[int]=None
    name: Optional[str]=None
    base_rate: Optional[float]=None
    hourly_rate: Optional[float]=None
    is_default: Optional[int]=None
    rules_json: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[Any]=None


class ReadVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Floors(BaseModel):
    lot_id: Optional[int]=None
    level_name: Optional[str]=None
    floor_capacity: Optional[int]=None
    created_at: Optional[Any]=None


class ReadFloors(BaseModel):
    lot_id: Optional[int]=None
    level_name: Optional[str]=None
    floor_capacity: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    floor_id: Optional[int]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    sensor_id: Optional[str]=None
    updated_at: Optional[Any]=None


class ReadParkingSpots(BaseModel):
    floor_id: Optional[int]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    sensor_id: Optional[str]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tickets(BaseModel):
    lot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    spot_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    status: Optional[str]=None
    final_fee: Optional[float]=None
    created_at: Optional[Any]=None


class ReadTickets(BaseModel):
    lot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    spot_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    status: Optional[str]=None
    final_fee: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    ticket_id: Optional[int]=None
    amount: Optional[float]=None
    payment_method: Optional[str]=None
    status: Optional[str]=None
    transaction_ref: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTransactions(BaseModel):
    ticket_id: Optional[int]=None
    amount: Optional[float]=None
    payment_method: Optional[str]=None
    status: Optional[str]=None
    transaction_ref: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTickets(BaseModel):
    lot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    spot_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    status: Optional[str]=None
    final_fee: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFloors(BaseModel):
    lot_id: Optional[int]=None
    level_name: Optional[str]=None
    floor_capacity: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTicketsId(BaseModel):
    id: int = Field(...)
    lot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    spot_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    status: Optional[str]=None
    final_fee: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    phone: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    phone: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpots(BaseModel):
    floor_id: Optional[int]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    sensor_id: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[int]=None
    geo_location: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[int]=None
    geo_location: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFloorsId(BaseModel):
    id: int = Field(...)
    lot_id: Optional[int]=None
    level_name: Optional[str]=None
    floor_capacity: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRateCards(BaseModel):
    lot_id: Optional[int]=None
    name: Optional[str]=None
    base_rate: Optional[Any]=None
    hourly_rate: Optional[Any]=None
    is_default: Optional[int]=None
    rules_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRateCardsId(BaseModel):
    id: int = Field(...)
    lot_id: Optional[int]=None
    name: Optional[str]=None
    base_rate: Optional[Any]=None
    hourly_rate: Optional[Any]=None
    is_default: Optional[int]=None
    rules_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    ticket_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_method: Optional[str]=None
    status: Optional[str]=None
    transaction_ref: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: int = Field(...)
    ticket_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_method: Optional[str]=None
    status: Optional[str]=None
    transaction_ref: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: int = Field(...)
    floor_id: Optional[int]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    sensor_id: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTicketsIdQueryParams(BaseModel):
    """Query parameter validation for get_tickets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTicketsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tickets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFloorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_floors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRateCardsIdQueryParams(BaseModel):
    """Query parameter validation for get_rate_cards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRateCardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_rate_cards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFloorsIdQueryParams(BaseModel):
    """Query parameter validation for get_floors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
