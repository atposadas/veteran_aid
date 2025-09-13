from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship

from common.core import db

class Housing(db.Model):

    # searchable: address, borough, postcode, project
    __tablename__ = "housing"
    id = Column(Integer, primary_key=True)
    address = Column(String(255))
    borough = Column(String(255))
    postcode = Column(String(255))
    longitude = Column(Float(10))
    latitude = Column(Float(10))
    project = Column(String(255))
    complete_date = Column(DateTime(False))
    eas = Column(String(255))
    eliu = Column(Integer)
    vliu = Column(Integer)
    liu = Column(Integer)
    total_units = Column(Integer)
    url = Column(String(255))
    job_id = Column(Integer)
    healthcare_id = Column(Integer)
    # healthcare_list = relationship("HealthcareHousingAssociation", back_populates="housing")
    # jobs_list = relationship("HousingJobsAssociation", back_populates="housing")


    def as_dict(self):
       attributes = {c.name: getattr(self, c.name) for c in self.__table__.columns if c.name != 'id'}
       return {'attributes': attributes, 'id': self.id, 'type': 'housing'}
