from common.core import app, db
from models.healthcare import Healthcare
from models.housing import Housing
from models.jobs import Jobs
from flask import request
from sqlalchemy import text, func
from sqlalchemy.dialects.mysql import match

@app.route('/')
def root():
    return 'Hello'

@app.route('/api/search', methods=['GET'])
def search():
    model = request.args.get('model')
    query = request.args.get('query')
    page_num = request.args.get('page[number]')
    page_size = request.args.get('page[size]')

    if page_num is None:
        return 'Missing page number', 400
    
    if page_size is None:
        return 'Missing page size', 400
    
    page_num = int(page_num)
    page_size = int(page_size)

    if query is None:
        return 'Missing query', 400

    if model:
        if model == 'jobs':
            results = query_jobs(query)
        elif model == 'housing':
            results = query_housing(query)
        elif model == 'healthcare':
            results = query_healthcare(query)
        else:
            return 'Invalid model', 400
        old_total = results.count()
        if old_total > page_size:
            start = (int(page_num) - 1) * int(page_size)
            end = start + int(page_size)
            if start > old_total:
                results = []
            elif end < old_total:
                results = results[start:end]
            else:
                results = results[start:]
        return {'data': [result.as_dict() for result in results], 'meta': {'total': old_total}}, 200

    else:
        return query_all(query), 200
    
        
def query_jobs(query):
    cols_to_index = [Jobs.title, Jobs.description, Jobs.career_level, Jobs.level, Jobs.pay_frequency,
                      Jobs.location, Jobs.requirements, Jobs.residency_requirement]
    
    match_expression = match(
        *cols_to_index,
        against=query,
        in_natural_language_mode=True
    )
    results = db.session.query(Jobs).filter(match_expression > 0).order_by(match_expression.desc())
    if results is None or results.count() == 0:
        results = secondary_query(query, Jobs, cols_to_index)
    return results

def query_housing(query):
    cols_to_index = [Housing.address, Housing.borough, Housing.postcode, Housing.project]
    
    match_expression = match(
        *cols_to_index,
        against=query,
        in_natural_language_mode=True
    )
    results = db.session.query(Housing).filter(match_expression > 0).order_by(match_expression.desc())
    if results is None or results.count() == 0:
        results = secondary_query(query, Housing, cols_to_index)
    return results


def query_healthcare(query):
    cols_to_index = [Healthcare.name, Healthcare.ftype, Healthcare.classification, 
                     Healthcare.address, Healthcare.city, Healthcare.state]
    match_expression = match(
        *cols_to_index,
        against=query,
        in_natural_language_mode=True
    )
    results = db.session.query(Healthcare).filter(match_expression).order_by(match_expression.desc())
    if results is None or results.count() == 0:
        results = secondary_query(query, Healthcare, cols_to_index)
    return results

def secondary_query(query, table, columns):
    ilike_expression = db.or_(*[col.ilike(f'%{query}%') for col in columns])

    results = db.session.query(table).filter(ilike_expression).order_by(ilike_expression.desc())
    return results

def query_all(query):
    job_results = query_jobs(query)
    housing_results = query_housing(query)
    healthcare_results = query_healthcare(query)
    results = {'data': {'jobs': [job_result.as_dict() for job_result in job_results], 'job_count': job_results.count(),
                'housing': [housing_result.as_dict() for housing_result in housing_results], 'housing_count': housing_results.count(),
                'healthcare': [healthcare_result.as_dict() for healthcare_result in healthcare_results], 'healthcare_count': healthcare_results.count()}}
    return results