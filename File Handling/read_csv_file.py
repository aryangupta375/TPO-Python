import csv
with open("C:\\Users\\Aaryan\\OneDrive\\Documents\\Python\\File Handling\\Sample CSV\\departments.csv", newline='') as csvfile:
    data = csv.reader(csvfile, delimiter=',')
    for row in data:
        print(', '.join(row))