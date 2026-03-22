import csv

def load_data(file_path):
    """
    Učitava podatke iz CSV datoteke i vraća listu zapisa.
    """

    data = []

    with open(file_path, newline='', encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append(row)

    return data