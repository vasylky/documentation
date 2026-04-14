from django.db import models


class Conversation(models.Model):
    client_name = models.CharField(max_length=255)
    operator_name = models.CharField(max_length=255)
    subject = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    created_at = models.DateTimeField()

    class Meta:
        db_table = 'conversations'

    def __str__(self):
        return f"Conversation({self.client_name} -> {self.operator_name}: {self.subject})"
