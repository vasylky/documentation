"""
Views — thin wrappers that wire up the three-layer architecture.
Actual logic lives in BLL (service), data access in DAL (repository).
"""

from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from core.repository.conversation_repository_impl import ConversationRepositoryImpl
from core.service.conversation_service_impl import ConversationServiceImpl
from core.serializers import ConversationSerializer


def _get_service() -> ConversationServiceImpl:
    """Dependency Injection: create service with repository implementation."""
    repository = ConversationRepositoryImpl()
    return ConversationServiceImpl(repository)


def index_view(request):
    """GET / — home page with links and stats."""
    service = _get_service()
    count = len(service.get_all())
    html = f"""
    <html>
    <head><title>Lab 2 - Support System</title></head>
    <body style="font-family: sans-serif; max-width: 800px; margin: 40px auto;">
        <h1>Lab 2 — Conversations Support System</h1>
        <p>Records in DB: <strong>{count}</strong></p>
        <ul>
            <li><a href="/conversations/">Conversations (HTML CRUD)</a></li>
            <li><a href="/conversations/api/">GET /conversations/api/</a> — all conversations (JSON)</li>
            <li><a href="/conversations/import/">POST /conversations/import/</a> — import CSV into DB</li>
            <li><a href="/api/swagger/">Swagger UI</a></li>
        </ul>
    </body>
    </html>
    """
    return HttpResponse(html)


@extend_schema(request=None, responses={200: {'type': 'string'}}, summary='Import CSV into database')
@api_view(['POST'])
def import_csv_view(request):
    """POST /conversations/import/ — import CSV into database."""
    service = _get_service()
    service.import_csv("conversations.csv")
    count = len(service.get_all())
    return Response({"message": "CSV imported", "total_records": count})


@extend_schema(responses=ConversationSerializer(many=True), summary='Get all conversations')
@api_view(['GET'])
def get_all_view(request):
    """GET /conversations/ — get all conversations."""
    service = _get_service()
    conversations = service.get_all()
    serializer = ConversationSerializer(conversations, many=True)
    return Response(serializer.data)
