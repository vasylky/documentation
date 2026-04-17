from abc import ABC, abstractmethod
from typing import List, Optional

from core.model.conversation import Conversation


class ConversationRepository(ABC):
    """Interface for conversation data access (DAL)."""

    @abstractmethod
    def save_all(self, conversations: List[Conversation]) -> None:
        pass

    @abstractmethod
    def find_all(self) -> List[Conversation]:
        pass

    @abstractmethod
    def find_by_id(self, conversation_id: int) -> Optional[Conversation]:
        pass

    @abstractmethod
    def save(self, conversation: Conversation) -> Conversation:
        pass

    @abstractmethod
    def delete(self, conversation_id: int) -> None:
        pass
