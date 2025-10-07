from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def delete_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def put_students_student_id(db: Session, raw_data: schemas.PutStudentsStudentId):
    student_id: int = raw_data.student_id
    student_name: str = raw_data.student_name
    phone_number: str = raw_data.phone_number
    email: str = raw_data.email
    home_address: str = raw_data.home_address
    grade_level: str = raw_data.grade_level
    program_of_study: str = raw_data.program_of_study
    academic_performance: str = raw_data.academic_performance
    emergency_contact_name: str = raw_data.emergency_contact_name
    emergency_contact_phone: str = raw_data.emergency_contact_phone

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "email": email,
            "student_id": student_id,
            "grade_level": grade_level,
            "home_address": home_address,
            "phone_number": phone_number,
            "student_name": student_name,
            "program_of_study": program_of_study,
            "academic_performance": academic_performance,
            "emergency_contact_name": emergency_contact_name,
            "emergency_contact_phone": emergency_contact_phone,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    student_name: str = raw_data.student_name
    phone_number: str = raw_data.phone_number
    email: str = raw_data.email
    home_address: str = raw_data.home_address
    grade_level: str = raw_data.grade_level
    program_of_study: str = raw_data.program_of_study
    academic_performance: str = raw_data.academic_performance
    emergency_contact_name: str = raw_data.emergency_contact_name
    emergency_contact_phone: str = raw_data.emergency_contact_phone

    record_to_be_added = {
        "email": email,
        "grade_level": grade_level,
        "home_address": home_address,
        "phone_number": phone_number,
        "student_name": student_name,
        "program_of_study": program_of_study,
        "academic_performance": academic_performance,
        "emergency_contact_name": emergency_contact_name,
        "emergency_contact_phone": emergency_contact_phone,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res
