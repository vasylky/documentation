from typing import List, Optional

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

    def get_by_id(self, conversation_id: int) -> Optional[Conversation]:
        return self._repository.find_by_id(conversation_id)

    def create(self, client_name: str, operator_name: str, subject: str, status: str, created_at) -> Conversation:
        conversation = Conversation(
            client_name=client_name,
            operator_name=operator_name,
            subject=subject,
            status=status,
            created_at=created_at,
        )
        return self._repository.save(conversation)

    def update(self, conversation_id: int, client_name: str, operator_name: str, subject: str, status: str, created_at) -> Optional[Conversation]:
        conversation = self._repository.find_by_id(conversation_id)
        if conversation is None:
            return None
        conversation.client_name = client_name
        conversation.operator_name = operator_name
        conversation.subject = subject
        conversation.status = status
        conversation.created_at = created_at
        return self._repository.save(conversation)

    def delete(self, conversation_id: int) -> None:
        self._repository.delete(conversation_id)
