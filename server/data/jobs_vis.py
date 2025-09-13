import json
from datetime import datetime
import calendar
a = []
with open('json_files/housing.json', 'r') as file:
    data = json.load(file)
    i = 0
    for d in data:
        i += 1
        
        
        b = d['borough']
        lat = d['latitude']
        lon = d['longitude']
        a.append({'b': b, 'l': lat, 'lon': lon})
f = open('../../client/src/pages/HousingVisualization.json', 'w')
f.write(json.dumps(a, indent=4))
f.close()
        

        
