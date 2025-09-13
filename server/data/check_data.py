import json

# Read JSON data from a file
with open('json_files/housing.json', 'r') as file:
    json_data = json.load(file)

# Initialize a dictionary to store unique boroughs and their count
borough_counts = {}

# Iterate through the data to find unique boroughs and count occurrences
for entry in json_data:
    borough = entry['borough']
    if borough in borough_counts:
        borough_counts[borough] += 1
    else:
        borough_counts[borough] = 1

# Sort the borough counts by value in descending order
sorted_boroughs = sorted(borough_counts.items(), key=lambda x: x[1], reverse=True)

# Convert the sorted borough counts into the desired format
formatted_data = [{'name': borough[0], 'value': borough[1]} for borough in sorted_boroughs]

# Print the formatted data
print(formatted_data)
