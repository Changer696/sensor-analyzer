import sys
import csv
import re
LIMITS = {"C": (24, 48),"V":(4.89, 5.7)}
def main():
    try:
        if len(sys.argv) == 2:
            measurements = inputFromFile(sys.argv[1])
            for m in measurements:
                print(m)
            alerts = verifyLimits(measurements)
            for a in alerts:
                print(f"Alert:{a}")
    except IOError:
        sys.exit("Invalid input")

def inputFromFile(filename):
        results=[]
        citire = 0
        with open(filename) as csvfile:
            measures = csv.DictReader(csvfile)
            for measure in measures:
                if not re.fullmatch(r"-?\d+(\.\d+)?",measure['value']):
                    continue
                measure['value'] = float(measure['value'])
                results.append(measure)
        return results

def sortingSensors(nameList):
    tempSensors = []
    voltageSensors = []
    for n in namelist:
        if n['sens_type'] == "temperature sensor":
            tempSensors.append(n['sens_type'], n['value'], n['unit'])
        elif n['sens_type'] == 'voltage sensor':
            voltageSensors.append(n['sens_type'], n['value'], n['unit'])
        else:
            continue
    return tempSensors,voltageSensors

def verifyLimits(measurments):
    alerts = []
    for m in measurments:
        if m['unit'] not in LIMITS.keys():
            continue
        low, high = LIMITS[m['unit']]
        if not low<=m['value']<=high:
            alerts.append(m)
    return alerts




if __name__ == "__main__":
    main()