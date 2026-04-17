import csv
from datetime import timezone
from typing import List

from core.model.conversation import Conversation
from django.utils.dateparse import parse_datetime


class CsvReader:
    """Reads conversation data from a CSV file (DAL)."""

    @staticmethod
    def read(path: str) -> List[Conversation]:
        conversations = []

        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)  # skip header

            for row in reader:
                client_name, operator_name, subject, status, created_at = row
                conversations.append(
                    Conversation(
                        client_name=client_name,
                        operator_name=operator_name,
                        subject=subject,
                        status=status,
                        created_at=parse_datetime(created_at).replace(tzinfo=timezone.utc),
                    )
                )

        return conversations
