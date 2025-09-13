from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship

from common.core import db
from models.healthcare import Healthcare
from models.housing import Housing

class HealthcareHousingAssociation(db.Model):
    __tablename__ = "healthcare_housing_association"
    healthcare_id = Column(db.Integer, ForeignKey('healthcare.id'), primary_key=True)
    housing_id = Column(db.Integer, ForeignKey('housing.id'), primary_key=True)
    healthcare = relationship("Healthcare", back_populates="housing_list")
    housing = relationship("Housing", back_populates="healthcare_list")