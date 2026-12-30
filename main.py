import sys
import csv
import re
def main():
    try:
        if len(sys.argv) == 2:
            measurements = inputFromFile(sys.argv[1])
            for m in measurements:
                print(m)
    except IOError:
        sys.exit("Invalid input")

def inputFromFile(filename):
        results=[]
        with open(filename) as csvfile:
            measures = csv.DictReader(csvfile)
            for measure in measures:
                if not re.fullmatch(r"-?\d+(\.\d+)?",measure['value']):
                    continue
                measure['value'] = float(measure['value'])
                results.append(measure)
        return results


if __name__ == "__main__":
    main()