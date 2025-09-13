import json
import sys
sys.path.append('..')
from common.core import db, app
from models.healthcare_housing_association import HealthcareHousingAssociation
from models.healthcare_jobs_association import HealthcareJobsAssociation
from models.housing_jobs_association import HousingJobsAssociation
import numpy as np


def populate_Associations(context):
    HealthcareHousingAssociation.__table__.drop(db.engine)
    HealthcareJobsAssociation.__table__.drop(db.engine)
    HousingJobsAssociation.__table__.drop(db.engine)
    db.create_all()
    populate_HousingJobs(context)
    populate_HealthcareHousing(context)
    populate_HealthcareJobs(context)
    db.session.commit()



def populate_HousingJobs(context):
    with open('../data/housing.json', 'r') as file1:
        with open('../data/jobs.json', 'r') as file2:
            houses = json.load(file1)
            jobs = json.load(file2)

            for house_id, house in enumerate(houses, start=1):
                lat = float(house['latitude'])
                long = float(house['longitude'])
                closest_job_idx = dict()

                # get all euclidean distances
                for index, job in enumerate(jobs, start=1):
                    closest_job_idx[index] = np.sqrt((lat - float(job['latitude']))**2 + (long - float(job['longitude']))**2)
                
                # sort the indexs
                sorted_idx = dict(sorted(closest_job_idx.items(), key=lambda item: item[1]))
        
                for index, key in enumerate(sorted_idx.keys()):
                    db_row = HousingJobsAssociation(
                        housing_id = house_id,
                        jobs_id = key
                    )

                    with context:
                        db.session.add(db_row)

                    if index >= 4:
                        break

            for job_id, job in enumerate(jobs, start=1):
                lat = float(job['latitude'])
                long = float(job['longitude'])
                closest_house_idx = dict()

                # get all euclidean distances
                for index, house in enumerate(houses, start=1):
                    closest_house_idx[index] = np.sqrt((lat - float(house['latitude']))**2 + (long - float(house['longitude']))**2)
                
                # sort the indexs
                sorted_idx = dict(sorted(closest_house_idx.items(), key=lambda item: item[1]))
        
                for index, key in enumerate(sorted_idx.keys()):

                    existing_record = HousingJobsAssociation.query.filter_by(
                        housing_id=key,
                        jobs_id=job_id
                    ).first()

                    if existing_record is not None:
                        continue

                    db_row = HousingJobsAssociation(
                        housing_id = key,
                        jobs_id = job_id
                    )

                    with context:
                        db.session.add(db_row)

                    if index >= 4:
                        break

    
def populate_HealthcareJobs(context):
    with open('../data/healthcare.json', 'r') as file1:
        with open('../data/jobs.json', 'r') as file2:
            facilities = json.load(file1)
            jobs = json.load(file2)

            for healthcare_id, facility in enumerate(facilities, start=1):
                lat = float(facility['attributes']['lat'])
                long = float(facility['attributes']['long'])
                closest_job_idx = dict()

                # get all euclidean distances
                for index, job in enumerate(jobs, start=1):
                    closest_job_idx[index] = np.sqrt((lat - float(job['latitude']))**2 + (long - float(job['longitude']))**2)
                
                # sort the indexs
                sorted_idx = dict(sorted(closest_job_idx.items(), key=lambda item: item[1]))
        
                for index, key in enumerate(sorted_idx.keys()):
                    db_row = HealthcareJobsAssociation (
                        healthcare_id = healthcare_id,
                        jobs_id = key
                    )

                    with context:
                        db.session.add(db_row)

                    if index >= 4:
                        break

            for job_id, job in enumerate(jobs, start=1):
                lat = float(job['latitude'])
                long = float(job['longitude'])
                closest_facility_idx = dict()

                # get all euclidean distances
                for index, facility in enumerate(facilities, start=1):
                    closest_facility_idx[index] = np.sqrt((lat - float(facility['attributes']['lat']))**2 + (long - float(facility['attributes']['long']))**2)
                
                # sort the indexs
                sorted_idx = dict(sorted(closest_facility_idx.items(), key=lambda item: item[1]))
        
                for index, key in enumerate(sorted_idx.keys()):

                    existing_record = HealthcareJobsAssociation.query.filter_by(
                        healthcare_id=key,
                        jobs_id=job_id
                    ).first()

                    if existing_record is not None:
                        continue
                    
                    db_row = HealthcareJobsAssociation (
                        healthcare_id = key,
                        jobs_id = job_id
                    )

                    with context:
                        db.session.add(db_row)

                    if index >= 4:
                        break


def populate_HealthcareHousing(context):
    with open('../data/healthcare.json', 'r') as file1:
        with open('../data/housing.json', 'r') as file2:
            facilities = json.load(file1)
            housing = json.load(file2)

            for healthcare_id, facility in enumerate(facilities, start=1):
                lat = float(facility['attributes']['lat'])
                long = float(facility['attributes']['long'])
                closest_house_idx = dict()

                # get all euclidean distances
                for index, house in enumerate(housing, start=1):
                    closest_house_idx[index] = np.sqrt((lat - float(house['latitude']))**2 + (long - float(house['longitude']))**2)
                
                # sort the indexs
                sorted_idx = dict(sorted(closest_house_idx.items(), key=lambda item: item[1]))
        
                for index, key in enumerate(sorted_idx.keys()):
                    db_row = HealthcareHousingAssociation (
                        healthcare_id = healthcare_id,
                        housing_id = key
                    )

                    with context:
                        db.session.add(db_row)

                    if index >= 4:
                        break

            for house_id, house in enumerate(housing, start=1):
                lat = float(house['latitude'])
                long = float(house['longitude'])
                closest_facility_idx = dict()

                # get all euclidean distances
                for index, facility in enumerate(facilities, start=1):
                    closest_facility_idx[index] = np.sqrt((lat - float(facility['attributes']['lat']))**2 + (long - float(facility['attributes']['long']))**2)
                
                # sort the indexs
                sorted_idx = dict(sorted(closest_facility_idx.items(), key=lambda item: item[1]))
        
                for index, key in enumerate(sorted_idx.keys()):
                    existing_record = HealthcareHousingAssociation.query.filter_by(
                        healthcare_id=key,
                        housing_id=house_id
                    ).first()

                    if existing_record is not None:
                        continue
                    db_row = HealthcareHousingAssociation (
                        healthcare_id = key,
                        housing_id = house_id
                    )

                    with context:
                        db.session.add(db_row)

                    if index >= 4:
                        break


# if __name__ == "__main__":
#     context = app.app_context()
#     with context:
#         # Housing.__table__.drop(db.engine)
#         db.create_all()
#         populate_Associations(context)
#         db.session.commit()

# from datetime import datetime
# date = "2023-10-03T00:00:00.000"[:19].replace('T', " ")
# date_format = '%Y-%m-%d %H:%M:%S'

# date_obj = datetime.strptime(date, date_format)
# print(date_obj)
# HealthcareHousingAssociation.__table__.drop(db.engine)
with app.app_context() as context:
    populate_Associations(context)