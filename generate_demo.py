"""Deterministic demonstration data, NOT the university's supplied dataset."""
import csv
import os
import random
from datetime import date, timedelta
from healthcare.data import COLUMNS


def generate(path):
    rng = random.Random(4003)
    with open(path, 'w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=COLUMNS)
        writer.writeheader()
        for index in range(500):
            admitted = date(2025, 1, 1) + timedelta(days=rng.randrange(540))
            stay = rng.randrange(0, 32)
            condition = rng.choice(['Asthma', 'Diabetes', 'Hypertension', 'Arthritis', 'Cancer', 'Obesity'])
            bill = round(rng.uniform(500, 45000), 2)
            if index in (12, 99, 310):
                bill = 175000 + index
                stay = 95
            writer.writerow(dict(zip(COLUMNS, [f'Demo Patient {index + 1:03}', rng.randrange(1, 101),
                rng.choice(['Female', 'Male', 'Other']), rng.choice(['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']),
                condition, admitted.isoformat(), f'Demo Doctor {rng.randrange(1, 16)}',
                rng.choice(['Demo North Hospital', 'Demo South Hospital', 'Demo Central Hospital']),
                rng.choice(['Demo Provider A', 'Demo Provider B', 'Demo Provider C']), bill,
                rng.randrange(1, 501), rng.choice(['Emergency', 'Urgent', 'Elective']),
                (admitted + timedelta(days=stay)).isoformat(), rng.choice(['Demo Medication A', 'Demo Medication B', 'Demo Medication C']),
                rng.choice(['Normal', 'Abnormal', 'Inconclusive'])])))


if __name__ == '__main__':
    generate(os.path.join(os.path.dirname(__file__), 'data', 'demo_healthcare.csv'))
