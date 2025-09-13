from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_restful import Api
#import endpoints
import config as cfg



#app = Flask(__name__)
#CORS(app)
#app.config[
#    "SQLALCHEMY_DATABASE_URI"
#] = f"mysql+mysqlconnector://{cfg.mysql['user']}:{cfg.mysql['password']}@{cfg.mysql['host']}:{cfg.mysql['port']}/{cfg.mysql['db']}"

#api = Api(app)
#db = SQLAlchemy(app)

#api.add_resource(endpoints.Test, "/")
# @app.route("/")
# def home():
#     return "Hello I Am Here!"

# @app.route("/whois/<name>")
# def whois(name):
#     return "Hello, " + name + ", that is your name!"

# @app.route("/health_test")
# def health_test():
#     facilities = Healthcare.query.all()
#     health_list = []
#     for health in facilities:
#         health_list.append({'name': health.name, 'location': health.location, 'classification': health.classification, 'contact': health.contact})
        
#     return jsonify({'health': health_list})

# @app.route("/houses")
# def houses():
#     houses = str(Housing.query.all())
#     # houses_list = []
#     # for house in houses:
#     #     houses_list.append({'address': house.address, 'project': house.project, 'tu': house.total_units})
        
#     return jsonify({'housing': houses})


# class Healthcare(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(80))
#     location = db.Column(db.String(80))
#     ftype = db.Column(db.String(80))
#     classification = db.Column(db.String(80))
#     website = db.Column(db.String(80))
#     longitude = db.Column(db.Float(10))
#     latitude = db.Column(db.Float(10))
#     address = db.Column(db.String(255))
#     contact = db.Column(db.String(255)) # main phone number for now



# class Housing(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     address = db.Column(db.String(255))
#     longitude = db.Column(db.Float(10))
#     latitude = db.Column(db.Float(10))
#     project = db.Column(db.String(255))
#     complete_date = db.Column(db.DateTime(False))
#     eas = db.Column(db.String(255))
#     eliu = db.Column(db.Integer)
#     vliu = db.Column(db.Integer)
#     liu = db.Column(db.Integer)
#     total_units = db.Column(db.Integer)


# class Jobs(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     title = db.Column(db.String(255))
#     description = db.Column(db.String(255)) # big paragraph, adjust how many
#     full_part_time_indicator = db.Column(db.Integer)
#     pay_low_end = db.Column(db.Float(10))
#     pay_high_end = db.Column(db.Float(10))
#     pay_frequency = db.Column(db.String(255))
#     location = db.Column(db.String(255))
#     number_of_positions = db.Column(db.Integer)
#     requirements = db.Column(db.String(255)) # big paragraph, adjust how many characters
#     posting_date = db.Column(db.DateTime(False))
#     residency_requirement = db.Column(db.String(255)) 


# def populate_Housing():
#     with open('data/housing.json', 'r') as file:
#         houses = json.load(file)
#         for house in houses:
#             db_row = Housing(
#                 address=f"{house['house_number']} {house['street_name']}, {house['borough']}, {house['postcode']}",
#                 longitude=house['longitude'],
#                 latitude=house['latitude'],
#                 project=house['project_name'],
#                 complete_date=house['building_completion_date'],
#                 eas=house['extended_affordability_status'],
#                 eliu=house['extremely_low_income_units'],
#                 vliu=house['very_low_income_units'],
#                 liu=house['low_income_units'],
#                 total_units=house['total_units']  
#             )
#             db.session.add(db_row)
#     db.session.commit()
    
# def populate_Healthcare():
#     with open('data/healthcare.json', 'r') as file:
#         facilities = json.load(file)
#         count = 0
#         for facility in facilities:
#             db_row = Healthcare(
#                 name=facility['attributes']['name'],
#                 ftype=facility['type'],
#                 classification=facility['attributes']['classification'],
#                 website=facility['attributes']['website'],
#                 longitude=facility['attributes']['long'],
#                 latitude=facility['attributes']['lat'],
#                 address=f"{facility['attributes']['address']['physical']['address1']}, {facility['attributes']['address']['physical']['city']}, {facility['attributes']['address']['physical']['state']}, {facility['attributes']['address']['physical']['zip']}",
#                 contact=facility['attributes']['phone']['main']
#             )
#             db.session.add(db_row)
#     db.session.commit()

# def populate_Jobs():
#     with open('data/jobs.json', 'r') as file:
#         jobs = json.load(file)
#         for job in jobs:
#             db_row = Jobs(
#                 title=job['civil_service_title'],
#                 description=job['job_description'],
#                 full_part_time_indicator=job['full_time_part_time_indicator'],
#                 pay_low_end=job['salary_range_from'],
#                 pay_high_end=job['salary_range_to'],
#                 pay_frequency=job['salary_frequency'],
#                 location=job['work_location'],
#                 number_of_positions=job['number_of_positions'],
#                 requirements=job['minimum_qual_requirements'],
#                 posting_date=job['posting_date'],
#                 residency_requirement=job['residency_requirement']
#             )
#             db.session.add(db_row)
#     db.session.commit()

# with app.app_context():
#     # clean wipe of db and recreate
#     #Healthcare.__table__.drop(db.engine)
#     #Housing.__table__.drop(db.engine)
#     #Jobs.__table__.drop(db.engine)
#     populate_db()


#if __name__ == "__main__":
#    app.run(port=5000, debug=True)
