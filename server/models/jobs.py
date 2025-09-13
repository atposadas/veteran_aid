from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship

from common.core import db

class Jobs(db.Model):
    
    # searchable: title, description, career_level, level, pay_frequency, location, requirements, residency_requirement
    # description and requirements are big paragraphs, adjust String size

    __tablename__ = "jobs"
    id = Column(Integer, primary_key=True)
    title = Column(String(255))
    description = Column(String(255)) 
    full_part_time_indicator = Column(String(255))
    career_level = Column(String(255))
    level = Column(String(255))
    pay_low_end = Column(Float(10))
    pay_high_end = Column(Float(10))
    pay_frequency = Column(String(255))
    location = Column(String(255))
    longitude = Column(Float(10))
    latitude = Column(Float(10))
    number_of_positions = Column(String(255))
    requirements = Column(String(255)) 
    posting_date = Column(DateTime(False))
    residency_requirement = Column(String(255)) 
    url = Column(String(255))
    healthcare_id = Column(Integer)
    housing_id = Column(Integer)
    # healthcare_list = relationship("HealthcareJobsAssociation", back_populates="jobs")
    # housing_list = relationship("HousingJobsAssociation", back_populates="jobs")

    def as_dict(self):
       attributes = {c.name: getattr(self, c.name) for c in self.__table__.columns if c.name != 'id'}
       return {'attributes': attributes, 'id': self.id, 'type': 'jobs'}



