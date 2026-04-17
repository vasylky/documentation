"""
Views — thin wrappers that wire up the three-layer architecture.
Actual logic lives in BLL (service), data access in DAL (repository).
"""

from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema, inline_serializer
from rest_framework import serializers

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


@extend_schema(
    request=inline_serializer(
        name='LoginRequest',
        fields={
            'email': serializers.EmailField(),
            'password': serializers.CharField(min_length=4),
        }
    ),
    responses={
        200: inline_serializer(
            name='LoginResponse',
            fields={
                'access': serializers.CharField(),
                'refresh': serializers.CharField(),
            }
        )
    },
    summary='Login and get JWT token',
)
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """POST /auth/login/ — authenticate by email+password, return JWT."""
    email = request.data.get('email', '')
    password = request.data.get('password', '')

    if len(email) < 4:
        return Response({"error": "Email must be at least 4 characters"}, status=400)
    if len(password) < 4:
        return Response({"error": "Password must be at least 4 characters"}, status=400)

    # find or create user by email
    user, created = User.objects.get_or_create(
        email=email,
        defaults={'username': email},
    )
    if created:
        user.set_password(password)
        user.save()

    user = authenticate(username=user.username, password=password)
    if user is None:
        return Response({"error": "Invalid credentials"}, status=401)

    refresh = RefreshToken.for_user(user)
    return Response({
        "access": str(refresh.access_token),
        "refresh": str(refresh),
    })


@extend_schema(
    request=inline_serializer(
        name='RegisterRequest',
        fields={
            'email': serializers.EmailField(),
            'password': serializers.CharField(min_length=4),
        }
    ),
    responses={201: inline_serializer(
        name='RegisterResponse',
        fields={'message': serializers.CharField()}
    )},
    summary='Register a new user',
)
@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    """POST /auth/register/ — create a new user."""
    email = request.data.get('email', '')
    password = request.data.get('password', '')

    if len(email) < 4:
        return Response({"error": "Email must be at least 4 characters"}, status=400)
    if len(password) < 4:
        return Response({"error": "Password must be at least 4 characters"}, status=400)

    if User.objects.filter(email=email).exists():
        return Response({"error": "User with this email already exists"}, status=400)

    User.objects.create_user(username=email, email=email, password=password)
    return Response({"message": "User registered successfully"}, status=201)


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
