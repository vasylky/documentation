from django.urls import path
from core.views import import_csv_view, get_all_view

urlpatterns = [
    path('import/', import_csv_view, name='import_csv'),
    path('', get_all_view, name='get_all'),
]
