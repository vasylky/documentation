from abc import ABC, abstractmethod
from typing import List

from core.model.conversation import Conversation


class ConversationService(ABC):
    """Interface for conversation business logic (BLL)."""

    @abstractmethod
    def import_csv(self, path: str) -> None:
        pass

    @abstractmethod
    def get_all(self) -> List[Conversation]:
        pass
