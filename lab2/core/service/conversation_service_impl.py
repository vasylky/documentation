from typing import List

from core.model.conversation import Conversation
from core.repository.conversation_repository import ConversationRepository
from core.util.csv_reader import CsvReader


class ConversationServiceImpl:
    """Implementation of ConversationService (BLL).

    Uses ConversationRepository interface (not implementation) — Dependency Injection.
    """

    def __init__(self, repository: ConversationRepository):
        self._repository = repository

    def import_csv(self, path: str) -> None:
        conversations = CsvReader.read(path)
        self._repository.save_all(conversations)

    def get_all(self) -> List[Conversation]:
        return self._repository.find_all()
