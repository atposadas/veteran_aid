from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship

from common.core import db
from models.healthcare import Healthcare
from models.jobs import Jobs


class HealthcareJobsAssociation(db.Model):
    __tablename__ = "healthcare_jobs_association"
    healthcare_id = Column(ForeignKey("healthcare.id"), primary_key=True)
    jobs_id = Column(ForeignKey("jobs.id"), primary_key=True)
    healthcare = relationship("Healthcare", back_populates="jobs_list")
    jobs = relationship("Jobs", back_populates="healthcare_list")