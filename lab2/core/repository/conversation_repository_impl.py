from typing import List

from core.model.conversation import Conversation
from core.repository.conversation_repository import ConversationRepository


class ConversationRepositoryImpl(ConversationRepository):
    """ORM implementation of ConversationRepository (DAL)."""

    def save_all(self, conversations: List[Conversation]) -> None:
        Conversation.objects.bulk_create(conversations)

    def find_all(self) -> List[Conversation]:
        return list(Conversation.objects.all())
