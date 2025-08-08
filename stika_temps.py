from pathlib import Path
import csv
import matplotlib.pyplot as plt
from datetime import datetime

#split the lines of text instead of a giant paragraph
path = Path('sitka_weather_2018_full.csv')
lines = path.read_text(encoding = 'utf-8').splitlines()

#start with the header row
reader = csv.reader(lines)
header_row = next(reader)
 # Processing the info from the file
dates = []
high_temps = []
low_temps = []

for row in reader:
    try:
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        print(current_date)
        high = int(row[8])
    except ValueError as e:
        print(current_date)
    else:
        low = int(row[9])
        dates.append(current_date)
        high_temps.append(high)
        low_temps.append(low)

 #Graphing the processed data
plt.style.use('dark_background') 
figure, graph = plt.subplots()
graph.plot(dates, high_temps, color = 'red')
graph.plot(dates, low_temps, color = 'blue')
graph.fill_between(dates, high_temps, low_temps, color='blue', alpha=0.5)

graph.set_title('Daily Temps for 2018 in Sitka, Alaska', fontsize = 24)
figure.autofmt_xdate()
graph.set_ylabel('Temp (F)',fontsize = 12)
plt.show()