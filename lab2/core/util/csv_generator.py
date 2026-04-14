"""
CSV Generator — standalone module to generate conversations.csv with 1000 rows.
Run from command line: python -m core.util.csv_generator
"""

import csv
import random
from datetime import datetime, timedelta


CLIENTS = [
    "Ivan Petrenko", "Olena Shevchenko", "Mykola Bondarenko",
    "Anna Kovalenko", "Dmytro Tkachenko", "Yulia Melnyk",
    "Serhiy Lysenko", "Kateryna Moroz", "Taras Boyko",
    "Oksana Marchenko", "Volodymyr Savchenko", "Nataliia Rudenko",
    "Andrii Polishchuk", "Iryna Kravchenko", "Oleksandr Oliinyk",
]

OPERATORS = [
    "Operator_Vasyl", "Operator_Maryna", "Operator_Roman",
    "Operator_Daryna", "Operator_Bohdan",
]

SUBJECTS = [
    "Payment issue", "Account locked", "Refund request",
    "Technical support", "Password reset", "Billing question",
    "Service outage", "Feature request", "Bug report",
    "Subscription cancel", "Delivery problem", "Login error",
]

STATUSES = ["open", "in_progress", "resolved", "closed"]


def generate_csv(path: str = "conversations.csv", rows: int = 1000) -> None:
    start_date = datetime(2025, 1, 1)

    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["client_name", "operator_name", "subject", "status", "created_at"])

        for _ in range(rows):
            client = random.choice(CLIENTS)
            operator = random.choice(OPERATORS)
            subject = random.choice(SUBJECTS)
            status = random.choice(STATUSES)
            created_at = start_date + timedelta(
                days=random.randint(0, 365),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59),
            )

            writer.writerow([client, operator, subject, status, created_at.isoformat()])

    print(f"CSV created: {path} ({rows} rows)")


if __name__ == "__main__":
    generate_csv()
