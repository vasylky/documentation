"""
Management command to import conversations from CSV into the database.

Demonstrates the three-layer architecture:
  DAL: ConversationRepositoryImpl (ORM) + CsvReader
  BLL: ConversationServiceImpl (uses repository interface via DI)
  PL:  ConversationController (interface only, no logic)

Usage:
  python manage.py import_csv
  python manage.py import_csv --path custom_file.csv
"""

from django.core.management.base import BaseCommand

from core.repository.conversation_repository_impl import ConversationRepositoryImpl
from core.service.conversation_service_impl import ConversationServiceImpl


class Command(BaseCommand):
    help = 'Import conversations from CSV file into the database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--path',
            type=str,
            default='conversations.csv',
            help='Path to CSV file (default: conversations.csv)',
        )

    def handle(self, *args, **options):
        path = options['path']

        # Dependency Injection: inject repository implementation into service
        repository = ConversationRepositoryImpl()
        service = ConversationServiceImpl(repository)

        self.stdout.write(f"Reading CSV from: {path}")
        service.import_csv(path)

        count = len(service.get_all())
        self.stdout.write(self.style.SUCCESS(f"Successfully imported. Total records in DB: {count}"))
