import json
import sys
sys.path.append('..')
from common.core import db, app
from models.housing import Housing
from models.healthcare import Healthcare
from models.jobs import Jobs
import numpy as np
import requests
import urllib.parse

def populate_db(context):
    populate_Healthcare(context)
    populate_Housing(context)
    populate_Jobs(context)



def populate_Housing(context):
    with open('../data/housing.json', 'r') as file:
        with open('../data/healthcare.json', 'r') as file2:
            with open('../data/jobs.json', 'r') as file3:
                houses = json.load(file)
                facilities = json.load(file2)
                jobs = json.load(file3)
                for house in houses:
                    lat = float(house['latitude'])
                    long = float(house['longitude'])
                    closest_facility_idx = np.argmin([np.sqrt((lat - float(facility['attributes']['lat']))**2 + (long - float(facility['attributes']['long']))**2) for facility in facilities])
                    closest_job_idx = np.argmin([np.sqrt((lat - float(job['latitude']))**2 + (long - float(job['longitude']))**2) for job in jobs])  
                    db_row = Housing(
                        address=f"{house['house_number']} {house['street_name']}, {house['borough']}, {house['postcode']}",
                        borough=house['borough'],
                        postcode=house['postcode'],
                        longitude=house['longitude'],
                        latitude=house['latitude'],
                        project=house['project_name'],
                        complete_date=house['building_completion_date'],
                        eas=house['extended_affordability_status'],
                        eliu=house['extremely_low_income_units'],
                        vliu=house['very_low_income_units'],
                        liu=house['low_income_units'],
                        total_units=house['total_units'],
                        url=house['URL'],
                        healthcare_id=closest_facility_idx+1,
                        jobs_id=closest_job_idx+1
                    )
                    with context:
                        db.session.add(db_row)
    
def populate_Healthcare(context):
    with open('../data/healthcare.json', 'r') as file:
        with open('../data/jobs.json', 'r') as file2:
            with open('../data/housing.json', 'r') as file3:
                    facilities = json.load(file)
                    jobs = json.load(file2)
                    houses = json.load(file3)
                    for facility in facilities:
                        lat = facility['attributes']['lat']
                        long = facility['attributes']['long']
                        closest_house_idx = np.argmin([np.sqrt((lat - float(house['latitude']))**2 + (long - float(house['longitude']))**2) for house in houses])
                        closest_job_idx = np.argmin([np.sqrt((lat - float(job['latitude']))**2 + (long - float(job['longitude']))**2) for job in jobs])
                        db_row = Healthcare(
                            name=facility['attributes']['name'],
                            ftype=facility['type'],
                            classification=facility['attributes']['classification'],
                            website=facility['attributes']['website'],
                            longitude=facility['attributes']['long'],
                            latitude=facility['attributes']['lat'],
                            address=f"{facility['attributes']['address']['physical']['address1']}, {facility['attributes']['address']['physical']['city']}, {facility['attributes']['address']['physical']['state']}, {facility['attributes']['address']['physical']['zip']}",
                            city=facility['attributes']['address']['physical']['city'],
                            state=facility['attributes']['address']['physical']['state'],
                            postal_code=facility['attributes']['address']['physical']['zip'],
                            contact=facility['attributes']['phone']['main'],
                            url=facility['URL'],
                            housing_id=closest_house_idx+1,
                            jobs_id=closest_job_idx+1
                        )
                        with context:
                            db.session.add(db_row)


def populate_Jobs(context):
    with open('../data/jobs.json', 'r') as file:
        with open('../data/healthcare.json', 'r') as file2:
            with open('../data/housing.json', 'r') as file3:
                facilities = json.load(file2)
                jobs = json.load(file)
                houses = json.load(file3)
                for job in jobs:
                    lat = float(job['latitude'])
                    long = float(job['longitude'])
                    closest_facility_idx = np.argmin([np.sqrt((lat - float(facility['attributes']['lat']))**2 + (long - float(facility['attributes']['long']))**2) for facility in facilities])
                    closest_house_idx = np.argmin([np.sqrt((lat - float(house['latitude']))**2 + (long - float(house['longitude']))**2) for house in houses])
                    db_row = Jobs(
                        title=job['civil_service_title'],
                        description=job['job_description'],
                        full_part_time_indicator=job['full_time_part_time_indicator'],
                        career_level=job['career_level'],
                        level=job['level'],
                        pay_low_end=job['salary_range_from'],
                        pay_high_end=job['salary_range_to'],
                        pay_frequency=job['salary_frequency'],
                        location=job['work_location'],
                        number_of_positions=job['number_of_positions'],
                        requirements=job['minimum_qual_requirements'],
                        posting_date=job['posting_date'],
                        residency_requirement=job['residency_requirement'],
                        url=job['URL'],
                        housing_id=closest_house_idx+1,
                        healthcare_id=closest_facility_idx+1
                    )
                    with context:
                        db.session.add(db_row)

if __name__ == "__main__":
    context = app.app_context()
    with context:
        Housing.__table__.drop(db.engine)
        db.create_all()
        populate_Housing(context)
        db.session.commit()

