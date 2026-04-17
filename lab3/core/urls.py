from django.urls import path
from core.views import import_csv_view, get_all_view
from core.controller.conversation_views import (
    conversation_list,
    conversation_create,
    conversation_edit,
    conversation_delete,
)

urlpatterns = [
    # API endpoints (JSON)
    path('import/', import_csv_view, name='import_csv'),
    path('api/', get_all_view, name='get_all'),

    # MVC views (HTML)
    path('', conversation_list, name='conversation_list'),
    path('create/', conversation_create, name='conversation_create'),
    path('<int:pk>/edit/', conversation_edit, name='conversation_edit'),
    path('<int:pk>/delete/', conversation_delete, name='conversation_delete'),
]
