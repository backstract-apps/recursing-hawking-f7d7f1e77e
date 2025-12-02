from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_tickets_id(db: Session, id: int):

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))

    tickets_one = query.first()

    tickets_one = (
        (
            tickets_one.to_dict()
            if hasattr(tickets_one, "to_dict")
            else vars(tickets_one)
        )
        if tickets_one
        else tickets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_one": tickets_one},
    }
    return res


async def post_tickets(db: Session, raw_data: schemas.PostTickets):
    lot_id: int = raw_data.lot_id
    vehicle_id: int = raw_data.vehicle_id
    spot_id: int = raw_data.spot_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    status: str = raw_data.status
    final_fee: float = raw_data.final_fee
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "lot_id": lot_id,
        "status": status,
        "spot_id": spot_id,
        "exit_time": exit_time,
        "final_fee": final_fee,
        "created_at": created_at,
        "entry_time": entry_time,
        "vehicle_id": vehicle_id,
    }
    new_tickets = models.Tickets(**record_to_be_added)
    db.add(new_tickets)
    db.commit()
    db.refresh(new_tickets)
    tickets_inserted_record = new_tickets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_inserted_record": tickets_inserted_record},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def get_floors(db: Session):

    query = db.query(models.Floors)

    floors_all = query.all()
    floors_all = (
        [new_data.to_dict() for new_data in floors_all] if floors_all else floors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"floors_all": floors_all},
    }
    return res


async def get_parking_lots(db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def post_floors(db: Session, raw_data: schemas.PostFloors):
    lot_id: int = raw_data.lot_id
    level_name: str = raw_data.level_name
    floor_capacity: int = raw_data.floor_capacity
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "lot_id": lot_id,
        "created_at": created_at,
        "level_name": level_name,
        "floor_capacity": floor_capacity,
    }
    new_floors = models.Floors(**record_to_be_added)
    db.add(new_floors)
    db.commit()
    db.refresh(new_floors)
    floors_inserted_record = new_floors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"floors_inserted_record": floors_inserted_record},
    }
    return res


async def get_rate_cards(db: Session):

    query = db.query(models.RateCards)

    rate_cards_all = query.all()
    rate_cards_all = (
        [new_data.to_dict() for new_data in rate_cards_all]
        if rate_cards_all
        else rate_cards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rate_cards_all": rate_cards_all},
    }
    return res


async def put_tickets_id(db: Session, raw_data: schemas.PutTicketsId):
    id: int = raw_data.id
    lot_id: int = raw_data.lot_id
    vehicle_id: int = raw_data.vehicle_id
    spot_id: int = raw_data.spot_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    status: str = raw_data.status
    final_fee: float = raw_data.final_fee
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))
    tickets_edited_record = query.first()

    if tickets_edited_record:
        for key, value in {
            "id": id,
            "lot_id": lot_id,
            "status": status,
            "spot_id": spot_id,
            "exit_time": exit_time,
            "final_fee": final_fee,
            "created_at": created_at,
            "entry_time": entry_time,
            "vehicle_id": vehicle_id,
        }.items():
            setattr(tickets_edited_record, key, value)

        db.commit()
        db.refresh(tickets_edited_record)

        tickets_edited_record = (
            tickets_edited_record.to_dict()
            if hasattr(tickets_edited_record, "to_dict")
            else vars(tickets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_edited_record": tickets_edited_record},
    }
    return res


async def delete_tickets_id(db: Session, id: int):

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tickets_deleted = record_to_delete.to_dict()
    else:
        tickets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_deleted": tickets_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    phone: str = raw_data.phone
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "phone": phone,
        "created_at": created_at,
        "first_name": first_name,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    phone: str = raw_data.phone
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "phone": phone,
            "created_at": created_at,
            "first_name": first_name,
            "is_verified": is_verified,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def post_parking_spots(db: Session, raw_data: schemas.PostParkingSpots):
    floor_id: int = raw_data.floor_id
    spot_number: str = raw_data.spot_number
    type: str = raw_data.type
    status: str = raw_data.status
    sensor_id: str = raw_data.sensor_id
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "type": type,
        "status": status,
        "floor_id": floor_id,
        "sensor_id": sensor_id,
        "updated_at": updated_at,
        "spot_number": spot_number,
    }
    new_parking_spots = models.ParkingSpots(**record_to_be_added)
    db.add(new_parking_spots)
    db.commit()
    db.refresh(new_parking_spots)
    parking_spots_inserted_record = new_parking_spots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_inserted_record": parking_spots_inserted_record},
    }
    return res


async def put_parking_lots_id(db: Session, raw_data: schemas.PutParkingLotsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    address: str = raw_data.address
    total_capacity: int = raw_data.total_capacity
    geo_location: str = raw_data.geo_location
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "owner_id": owner_id,
            "is_active": is_active,
            "created_at": created_at,
            "geo_location": geo_location,
            "total_capacity": total_capacity,
        }.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()
        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res


async def delete_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_parking_lots(db: Session, raw_data: schemas.PostParkingLots):
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    address: str = raw_data.address
    total_capacity: int = raw_data.total_capacity
    geo_location: str = raw_data.geo_location
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "address": address,
        "owner_id": owner_id,
        "is_active": is_active,
        "created_at": created_at,
        "geo_location": geo_location,
        "total_capacity": total_capacity,
    }
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
    }
    return res


async def put_floors_id(db: Session, raw_data: schemas.PutFloorsId):
    id: int = raw_data.id
    lot_id: int = raw_data.lot_id
    level_name: str = raw_data.level_name
    floor_capacity: int = raw_data.floor_capacity
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Floors)
    query = query.filter(and_(models.Floors.id == id))
    floors_edited_record = query.first()

    if floors_edited_record:
        for key, value in {
            "id": id,
            "lot_id": lot_id,
            "created_at": created_at,
            "level_name": level_name,
            "floor_capacity": floor_capacity,
        }.items():
            setattr(floors_edited_record, key, value)

        db.commit()
        db.refresh(floors_edited_record)

        floors_edited_record = (
            floors_edited_record.to_dict()
            if hasattr(floors_edited_record, "to_dict")
            else vars(floors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"floors_edited_record": floors_edited_record},
    }
    return res


async def delete_floors_id(db: Session, id: int):

    query = db.query(models.Floors)
    query = query.filter(and_(models.Floors.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        floors_deleted = record_to_delete.to_dict()
    else:
        floors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"floors_deleted": floors_deleted},
    }
    return res


async def get_rate_cards_id(db: Session, id: int):

    query = db.query(models.RateCards)
    query = query.filter(and_(models.RateCards.id == id))

    rate_cards_one = query.first()

    rate_cards_one = (
        (
            rate_cards_one.to_dict()
            if hasattr(rate_cards_one, "to_dict")
            else vars(rate_cards_one)
        )
        if rate_cards_one
        else rate_cards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rate_cards_one": rate_cards_one},
    }
    return res


async def post_rate_cards(db: Session, raw_data: schemas.PostRateCards):
    lot_id: int = raw_data.lot_id
    name: str = raw_data.name
    base_rate: float = raw_data.base_rate
    hourly_rate: float = raw_data.hourly_rate
    is_default: int = raw_data.is_default
    rules_json: str = raw_data.rules_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "lot_id": lot_id,
        "base_rate": base_rate,
        "created_at": created_at,
        "is_default": is_default,
        "rules_json": rules_json,
        "hourly_rate": hourly_rate,
    }
    new_rate_cards = models.RateCards(**record_to_be_added)
    db.add(new_rate_cards)
    db.commit()
    db.refresh(new_rate_cards)
    rate_cards_inserted_record = new_rate_cards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rate_cards_inserted_record": rate_cards_inserted_record},
    }
    return res


async def put_rate_cards_id(db: Session, raw_data: schemas.PutRateCardsId):
    id: int = raw_data.id
    lot_id: int = raw_data.lot_id
    name: str = raw_data.name
    base_rate: float = raw_data.base_rate
    hourly_rate: float = raw_data.hourly_rate
    is_default: int = raw_data.is_default
    rules_json: str = raw_data.rules_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.RateCards)
    query = query.filter(and_(models.RateCards.id == id))
    rate_cards_edited_record = query.first()

    if rate_cards_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "lot_id": lot_id,
            "base_rate": base_rate,
            "created_at": created_at,
            "is_default": is_default,
            "rules_json": rules_json,
            "hourly_rate": hourly_rate,
        }.items():
            setattr(rate_cards_edited_record, key, value)

        db.commit()
        db.refresh(rate_cards_edited_record)

        rate_cards_edited_record = (
            rate_cards_edited_record.to_dict()
            if hasattr(rate_cards_edited_record, "to_dict")
            else vars(rate_cards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rate_cards_edited_record": rate_cards_edited_record},
    }
    return res


async def delete_rate_cards_id(db: Session, id: int):

    query = db.query(models.RateCards)
    query = query.filter(and_(models.RateCards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rate_cards_deleted = record_to_delete.to_dict()
    else:
        rate_cards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rate_cards_deleted": rate_cards_deleted},
    }
    return res


async def get_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    parking_spots_one = query.first()

    parking_spots_one = (
        (
            parking_spots_one.to_dict()
            if hasattr(parking_spots_one, "to_dict")
            else vars(parking_spots_one)
        )
        if parking_spots_one
        else parking_spots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_one": parking_spots_one},
    }
    return res


async def get_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def delete_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_spots_deleted = record_to_delete.to_dict()
    else:
        parking_spots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_deleted": parking_spots_deleted},
    }
    return res


async def get_parking_spots(db: Session):

    query = db.query(models.ParkingSpots)

    parking_spots_all = query.all()
    parking_spots_all = (
        [new_data.to_dict() for new_data in parking_spots_all]
        if parking_spots_all
        else parking_spots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_all": parking_spots_all},
    }
    return res


async def post_transactions(db: Session, raw_data: schemas.PostTransactions):
    ticket_id: int = raw_data.ticket_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    status: str = raw_data.status
    transaction_ref: str = raw_data.transaction_ref
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "ticket_id": ticket_id,
        "created_at": created_at,
        "payment_method": payment_method,
        "transaction_ref": transaction_ref,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(db: Session, raw_data: schemas.PutTransactionsId):
    id: int = raw_data.id
    ticket_id: int = raw_data.ticket_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    status: str = raw_data.status
    transaction_ref: str = raw_data.transaction_ref
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "ticket_id": ticket_id,
            "created_at": created_at,
            "payment_method": payment_method,
            "transaction_ref": transaction_ref,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()
        db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_tickets(db: Session):

    query = db.query(models.Tickets)

    tickets_all = query.all()
    tickets_all = (
        [new_data.to_dict() for new_data in tickets_all] if tickets_all else tickets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_all": tickets_all},
    }
    return res


async def get_floors_id(db: Session, id: int):

    query = db.query(models.Floors)
    query = query.filter(and_(models.Floors.id == id))

    floors_one = query.first()

    floors_one = (
        (floors_one.to_dict() if hasattr(floors_one, "to_dict") else vars(floors_one))
        if floors_one
        else floors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"floors_one": floors_one},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "make": make,
            "color": color,
            "model": model,
            "user_id": user_id,
            "created_at": created_at,
            "license_plate": license_plate,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def get_transactions(db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "make": make,
        "color": color,
        "model": model,
        "user_id": user_id,
        "created_at": created_at,
        "license_plate": license_plate,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_parking_spots_id(db: Session, raw_data: schemas.PutParkingSpotsId):
    id: int = raw_data.id
    floor_id: int = raw_data.floor_id
    spot_number: str = raw_data.spot_number
    type: str = raw_data.type
    status: str = raw_data.status
    sensor_id: str = raw_data.sensor_id
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))
    parking_spots_edited_record = query.first()

    if parking_spots_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "status": status,
            "floor_id": floor_id,
            "sensor_id": sensor_id,
            "updated_at": updated_at,
            "spot_number": spot_number,
        }.items():
            setattr(parking_spots_edited_record, key, value)

        db.commit()
        db.refresh(parking_spots_edited_record)

        parking_spots_edited_record = (
            parking_spots_edited_record.to_dict()
            if hasattr(parking_spots_edited_record, "to_dict")
            else vars(parking_spots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_edited_record": parking_spots_edited_record},
    }
    return res
