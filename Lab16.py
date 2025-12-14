"""
Lab 16: PLot Other Data
Gavin Kidd
This program plots the temperature data of death valley in 2018 given a CSV file
12/14/2025
"""
import matplotlib.pyplot as plt
from pathlib import Path
import csv
from datetime import datetime

#Doing this to make the x-axis only display the month
import matplotlib.dates as mdates

class Main:
    path = Path('death_valley_2018_simple.csv')
    lines = path.read_text(encoding='utf-8').splitlines()

    reader = csv.reader(lines)
    header_row = next(reader)

    dates, highs, lows = [], [],[]

    for row in reader:
        try:
            current_date = datetime.strptime(row[2], '%Y-%m-%d')
            high = int(row[4])
            low = int(row[5])
        except ValueError:
            continue
        dates.append(current_date)
        highs.append(high)
        lows.append(low)

    fig, ax = plt.subplots()
    ax.plot(dates, highs, color='red')
    ax.plot(dates, lows, color='blue')
    ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.2)

    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
    ax.set_title('Death Valley Temperature Data, 2018')
    ax.set_xlabel('Month')
    fig.autofmt_xdate()
    ax.set_ylabel('Temperature')
    ax.tick_params(labelsize=14)

    plt.show()

if __name__ == '__main__':
    Main()