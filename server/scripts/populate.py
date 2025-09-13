import json
import sys
sys.path.append('..')
from common.core import db, app
from models.housing import Housing
from models.healthcare import Healthcare
from models.jobs import Jobs
import numpy as np
from datetime import datetime
import pandas as pd
import requests
import urllib.parse

def populate_db(context):
    with context:
        Jobs.__table__.drop(db.engine)
        Housing.__table__.drop(db.engine)
        Healthcare.__table__.drop(db.engine)
        db.create_all()
        populate_Healthcare(context)
        populate_Housing(context)
        populate_Jobs(context)
        db.session.commit()

    # populate_Healthcare(context)
    # populate_Housing(context)
    # populate_Jobs(context)


def populate_Housing(context):
    housing = pd.read_csv('../scripts/new_housing.csv')

    for index, house in housing.iterrows():
        date = house['complete_date'][:19].replace('T', " ")
        date_format = '%Y-%m-%d %H:%M:%S'
        db_row = Housing(
            address = str(house['address']),
            borough = str(house['borough']),
            postcode = str(house['postcode']),
            longitude = float(house['longitude']),
            latitude = float(house['latitude']),
            project = str(house['project']),
            complete_date = datetime.strptime(date, date_format),
            eas = str(house['eas']),
            eliu = int(house['eliu']),
            vliu = int(house['vliu']),
            liu = int(house['liu']),
            total_units = int(house['total_units']),
            url = str(house['url']),
            job_id = int(house['job_id']),
            healthcare_id = int(house['healthcare_id'])
        )

        with context:
            db.session.add(db_row)

        
    
def populate_Healthcare(context):
    healthcare = pd.read_csv('../scripts/new_healthcare.csv')

    for index, facility in healthcare.iterrows():
        db_row = Healthcare(
            name = str(facility['name']),
            ftype = str(facility['ftype']),
            classification = str(facility['classification']),
            website = str(facility['website']),
            longitude = float(facility['longitude']),
            latitude = float(facility['latitude']),
            address = str(facility['address']),
            city = str(facility['city']),
            state = str(facility['state']),
            postal_code = str(facility['postal_code']),
            contact = str(facility['contact']),
            url = str(facility['url']),
            job_id = int(facility['job_id']),
            housing_id = int(facility['housing_id'])
        )

        with context:
            db.session.add(db_row)


def populate_Jobs(context):
    jobs = pd.read_csv('../scripts/new_jobs.csv')

    for index, job in jobs.iterrows():
        date = job['posting_date'][:19].replace('T', " ")
        date_format = '%Y-%m-%d %H:%M:%S'
        db_row = Jobs(
            title=str(job['title']),
            description=str(job['description']),
            full_part_time_indicator=str(job['full_part_time_indicator']),
            career_level=str(job['career_level']),
            level=str(job['level']),
            pay_low_end=float(job['pay_low_end']),
            pay_high_end=float(job['pay_high_end']),
            pay_frequency=str(job['pay_frequency']),
            location=str(job['location']),
            longitude=float(job['longitude']),
            latitude=float(job['latitude']),
            number_of_positions=str(job['number_of_positions']),
            requirements=str(job['requirements']),
            posting_date=datetime.strptime(date, date_format),
            residency_requirement=str(job['residency_requirement']),
            url=str(job['url']),
            housing_id=int(job['housing_id']),
            healthcare_id=int(job['healthcare_ids'])
        )

        with context:
            db.session.add(db_row)

# if __name__ == "__main__":
#     context = app.app_context()
#     with context:
#         q = db.session.execute("SHOW CREATE TABLE healthcare").fetchall()
#         print(q[0][1])
#         # db.session.execute("ALTER TABLE healthcare DROP INDEX name")
#         # for i in range (2,26):
#         #     db.session.execute(f"ALTER TABLE healthcare DROP INDEX name_{i}")
#         # db.session.execute("ALTER TABLE healthcare ADD FULLTEXT INDEX(name, ftype, classification, address, city, state)")

if __name__ == "__main__":
    populate_db(app.app_context())
