import sys
import csv
try:
    if len(sys.argv) == 2:
        with open('measurements.csv') as csvfile:
            measures = csv.DictReader(csvfile)
            for measure in measures:
                print(f"Time: {measure['time']},Sensor Type:{measure['sens_type']},Value:{measure['value']}{measure['unit']}")


except IOError:
    sys.exit()