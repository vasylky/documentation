from typing import List, Optional

from core.model.conversation import Conversation
from core.repository.conversation_repository import ConversationRepository


class ConversationRepositoryImpl(ConversationRepository):
    """ORM implementation of ConversationRepository (DAL)."""

    def save_all(self, conversations: List[Conversation]) -> None:
        Conversation.objects.bulk_create(conversations)

    def find_all(self) -> List[Conversation]:
        return list(Conversation.objects.all())

    def find_by_id(self, conversation_id: int) -> Optional[Conversation]:
        try:
            return Conversation.objects.get(id=conversation_id)
        except Conversation.DoesNotExist:
            return None

    def save(self, conversation: Conversation) -> Conversation:
        conversation.save()
        return conversation

    def delete(self, conversation_id: int) -> None:
        Conversation.objects.filter(id=conversation_id).delete()
