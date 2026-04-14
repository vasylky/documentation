from abc import ABC, abstractmethod
from typing import List

from core.model.conversation import Conversation


class ConversationRepository(ABC):
    """Interface for conversation data access (DAL)."""

    @abstractmethod
    def save_all(self, conversations: List[Conversation]) -> None:
        pass

    @abstractmethod
    def find_all(self) -> List[Conversation]:
        pass
