from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from common.core import db

class Healthcare(db.Model):

    # searchable: name, ftype, classification, address, city, state
    __tablename__ = "healthcare"
    id = Column(Integer, primary_key=True)
    name = Column(String(80))
    ftype = Column(String(80))
    classification = Column(db.String(80))
    website = Column(String(80))
    longitude = Column(Float(10))
    latitude = Column(Float(10))
    address = Column(String(255))
    city = Column(String(255))
    state = Column(String(255))
    postal_code = Column(String(255))
    contact = Column(String(255)) # main phone number for now
    url = Column(String(255))
    job_id = Column(Integer)
    housing_id = Column(Integer)
    # housing_list = relationship("HealthcareHousingAssociation", back_populates="healthcare")
    # jobs_list = relationship("HealthcareJobsAssociation", back_populates="healthcare")


    def as_dict(self):
       attributes = {c.name: getattr(self, c.name) for c in self.__table__.columns if c.name != 'id'}
       return {'attributes': attributes, 'id': self.id, 'type': 'healthcare'}
