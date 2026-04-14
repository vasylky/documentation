from abc import ABC, abstractmethod

from django.http import HttpRequest, HttpResponse


class ConversationController(ABC):
    """Interface for conversation presentation layer (PL).

    The presentation layer currently has no logic
    and is represented only by interfaces.
    """

    @abstractmethod
    def import_csv(self, request: HttpRequest) -> HttpResponse:
        pass

    @abstractmethod
    def get_all(self, request: HttpRequest) -> HttpResponse:
        pass
