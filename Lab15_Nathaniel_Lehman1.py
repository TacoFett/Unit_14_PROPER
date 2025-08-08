"""Python
Nathaniel Lehman
Unit 15 OHUR Graph
8/8/25
"""

from pathlib import Path
import csv
import matplotlib.pyplot as plt
from datetime import datetime

path = Path('OHUR.csv')
lines = path.read_text(encoding = 'utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# count the numbering for our headers
# for index, col_title in enumerate(header_row):
#    print(f'{index} {col_title},', end=' ')
# print()

dates = []
unemployment_rate = []

for row in reader:
    try:
        current_date = datetime.strptime(row[0], '%Y-%m-%d')
        print(current_date)
        rates = float(row[1])
    except ValueError as e:
        print("Date Not Found")
    else:
        dates.append(current_date)
        unemployment_rate.append(rates)

plt.style.use('dark_background')
figure, graph = plt.subplots()
graph.plot(dates, unemployment_rate, color='red')
graph.set_title('Ohio Unemployment By Months (1976-2022)',fontsize=12)
figure.autofmt_xdate()
graph.set_ylabel('Unemployment Rates', fontsize= 12)
plt.show()