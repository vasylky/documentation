"""
Views — thin wrappers that wire up the three-layer architecture.
Actual logic lives in BLL (service), data access in DAL (repository).
"""

from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt

from core.repository.conversation_repository_impl import ConversationRepositoryImpl
from core.service.conversation_service_impl import ConversationServiceImpl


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
            <li><a href="/conversations/">GET /conversations/</a> — all conversations (JSON)</li>
            <li><a href="/conversations/import/">POST /conversations/import/</a> — import CSV into DB</li>
        </ul>
        <hr>
        <h3>Import CSV</h3>
        <form method="post" action="/conversations/import/">
            <button type="submit" style="padding: 10px 20px; font-size: 16px;">Import conversations.csv</button>
        </form>
    </body>
    </html>
    """
    return HttpResponse(html)


@csrf_exempt
def import_csv_view(request):
    """POST /conversations/import/ — import CSV into database."""
    service = _get_service()
    service.import_csv("conversations.csv")
    count = len(service.get_all())
    html = f"""
    <html>
    <head><title>Import Result</title></head>
    <body style="font-family: sans-serif; max-width: 800px; margin: 40px auto;">
        <h1>CSV Imported!</h1>
        <p>Total records in DB: <strong>{count}</strong></p>
        <a href="/">Back to home</a>
    </body>
    </html>
    """
    return HttpResponse(html)


def get_all_view(request):
    """GET /conversations/ — get all conversations."""
    service = _get_service()
    conversations = service.get_all()
    data = [
        {
            "id": c.id,
            "client_name": c.client_name,
            "operator_name": c.operator_name,
            "subject": c.subject,
            "status": c.status,
            "created_at": c.created_at.isoformat(),
        }
        for c in conversations
    ]
    return JsonResponse(data, safe=False)
