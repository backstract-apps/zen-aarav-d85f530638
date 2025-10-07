from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    student_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    home_address: Optional[str]=None
    grade_level: Optional[str]=None
    program_of_study: Optional[str]=None
    academic_performance: Optional[str]=None
    emergency_contact_name: Optional[str]=None
    emergency_contact_phone: Optional[str]=None


class ReadStudents(BaseModel):
    student_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    home_address: Optional[str]=None
    grade_level: Optional[str]=None
    program_of_study: Optional[str]=None
    academic_performance: Optional[str]=None
    emergency_contact_name: Optional[str]=None
    emergency_contact_phone: Optional[str]=None
    class Config:
        from_attributes = True




class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    student_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    home_address: Optional[str]=None
    grade_level: Optional[str]=None
    program_of_study: Optional[str]=None
    academic_performance: Optional[str]=None
    emergency_contact_name: Optional[str]=None
    emergency_contact_phone: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    student_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    home_address: Optional[str]=None
    grade_level: Optional[str]=None
    program_of_study: Optional[str]=None
    academic_performance: Optional[str]=None
    emergency_contact_name: Optional[str]=None
    emergency_contact_phone: Optional[str]=None

    class Config:
        from_attributes = True

