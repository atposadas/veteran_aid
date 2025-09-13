from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship

from common.core import db
from models.housing import Housing
from models.jobs import Jobs

class HousingJobsAssociation(db.Model):
    __tablename__ = "housing_jobs_association"
    housing_id = Column(ForeignKey("housing.id"), primary_key=True)
    jobs_id = Column(ForeignKey("jobs.id"), primary_key=True)
    housing = relationship("Housing", back_populates="jobs_list")
    jobs = relationship("Jobs", back_populates="housing_list")

