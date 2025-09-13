import json
from flask import Flask, jsonify
import pandas as pd 

app = Flask(__name__)
def populate_db():
    populate_Healthcare()


def populate_Healthcare():
    df = pd.read_csv('../data/healthcare.csv')
    image_urls = [i for i in df['image_url']]
    housing_ids = [i for i in df['housing_id']]
    jobs_ids = [i for i in df['job_id']]

    with open('../data/healthcare.json', 'r') as file:
        # list comprehension getting all image urls in original jobs.csv, extra with statement
        # columns = ['name', 'ftype', 'classification', 'website', 'longitude', 'latitude', 'address', 'city', 'state', 'postal_code', 'contact', 'url', 'job_id', 'housing_id']
        new_healthcare = pd.DataFrame()
        facilities = json.load(file)
        for facility in facilities:
            db_row = {
                'name': facility['attributes']['name'],
                'ftype': facility['type'],
                'classification': facility['attributes']['classification'],
                'website': facility['attributes']['website'],
                'longitude': facility['attributes']['long'],
                'latitude': facility['attributes']['lat'],
                'address': f"{facility['attributes']['address']['physical']['address1']}, {facility['attributes']['address']['physical']['city']}, {facility['attributes']['address']['physical']['state']}, {facility['attributes']['address']['physical']['zip']}",
                'city': facility['attributes']['address']['physical']['city'],
                'state': facility['attributes']['address']['physical']['state'],
                'postal_code': facility['attributes']['address']['physical']['zip'],
                'contact': facility['attributes']['phone']['main'],
                'url': image_urls.pop(0),
                'job_id': jobs_ids.pop(0),
                'housing_id': housing_ids.pop(0)
            }
            new_healthcare = pd.concat([new_healthcare, pd.DataFrame([db_row])], ignore_index=True)
        
        new_healthcare.to_csv('new_healthcare.csv')
            

def populate_Housing():
    df = pd.read_csv('../data/housing.csv')
    image_urls = [i for i in df['image_url']]
    jobs_id = [i for i in df['job_id']]
    healthcare_ids = [i for i in df['healthcare_id']]

    with open('../data/housing.json', 'r') as file:
        houses = json.load(file)
        new_housing = pd.DataFrame()
        for house in houses:
           
            db_row = {
                'address': f"{house['house_number']} {house['street_name']}, {house['borough']}, {house['postcode']}",
                'borough':house['borough'],
                'postcode':house['postcode'],
                'longitude': house['longitude'],
                'latitude': house['latitude'],
                'project': house['project_name'],
                'complete_date': house['building_completion_date'],
                'eas': house['extended_affordability_status'],
                'eliu': house['extremely_low_income_units'],
                'vliu': house['very_low_income_units'],
                'liu': house['low_income_units'],
                'total_units': house['total_units'],
                'url': image_urls.pop(0),
                'job_id': jobs_id.pop(0),
                'healthcare_id': healthcare_ids.pop(0)
            }

            new_housing = pd.concat([new_housing, pd.DataFrame([db_row])], ignore_index=True)
        new_housing.to_csv('new_housing.csv')


def populate_Jobs():
    df = pd.read_csv('../data/jobs.csv')
    image_urls = [i for i in df['image_url']]
    housing_ids = [i for i in df['housing_id']]
    healthcare_ids= [i for i in df['healthcare_id']]

    with open('../data/jobs.json', 'r') as file:
        # list comprehension getting all image urls in original jobs.csv, extra with statement
        new_jobs = pd.DataFrame()
        jobs = json.load(file)
        for job in jobs:
            db_row = {
                'title': job['civil_service_title'],
                'description': job['job_description'],
                'full_part_time_indicator': job['full_time_part_time_indicator'],
                'career_level': job['career_level'],
                'level': job['level'],
                'pay_low_end': job['salary_range_from'],
                'pay_high_end': job['salary_range_to'],
                'pay_frequency': job['salary_frequency'],
                'location': job['work_location'],
                'longitude': job['longitude'],
                'latitude': job['latitude'],
                'number_of_positions': job['number_of_positions'],
                'requirements': job['minimum_qual_requirements'],
                'posting_date': job['posting_date'],
                'residency_requirement': job['residency_requirement'],
                'url': image_urls.pop(0),
                'housing_id': housing_ids.pop(0),
                'healthcare_ids': healthcare_ids.pop(0)
            }
            new_jobs = pd.concat([new_jobs, pd.DataFrame([db_row])], ignore_index=True)
        
        new_jobs.to_csv('new_jobs.csv')
    




if __name__ == "__main__":
    populate_Jobs()
