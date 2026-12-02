'''import csv
with open("D:/Saraswati/SQL queries/file handling/Students Performance.csv",newline='') as csvfile:
    data = csv.reader(csvfile, delimiter='') 
    for row in data:
        print(''.join(row))
        
        
        
       '''
import csv

file_path = "D:/Saraswati/SQL queries/file handling/Students Performance.csv"

with open(file_path, newline="") as csvfile:
    data = csv.reader(csvfile, delimiter=",")
    for row in data:
        print(row)