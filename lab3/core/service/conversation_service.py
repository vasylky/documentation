from abc import ABC, abstractmethod
from typing import List, Optional

from core.model.conversation import Conversation


class ConversationService(ABC):
    """Interface for conversation business logic (BLL)."""

    @abstractmethod
    def import_csv(self, path: str) -> None:
        pass

    @abstractmethod
    def get_all(self) -> List[Conversation]:
        pass

    @abstractmethod
    def get_by_id(self, conversation_id: int) -> Optional[Conversation]:
        pass

    @abstractmethod
    def create(self, client_name: str, operator_name: str, subject: str, status: str, created_at) -> Conversation:
        pass

    @abstractmethod
    def update(self, conversation_id: int, client_name: str, operator_name: str, subject: str, status: str, created_at) -> Optional[Conversation]:
        pass

    @abstractmethod
    def delete(self, conversation_id: int) -> None:
        pass
