"""
MVC Controller — handles HTTP requests, uses BLL (service) for data,
renders HTML templates (View).
"""

from django.shortcuts import render, redirect

from core.repository.conversation_repository_impl import ConversationRepositoryImpl
from core.service.conversation_service_impl import ConversationServiceImpl


def _get_service() -> ConversationServiceImpl:
    """Dependency Injection: create service with repository implementation."""
    repository = ConversationRepositoryImpl()
    return ConversationServiceImpl(repository)


def conversation_list(request):
    """GET /conversations/list/ — display all conversations."""
    service = _get_service()
    conversations = service.get_all()
    return render(request, 'conversations/list.html', {'conversations': conversations})


def conversation_create(request):
    """GET/POST /conversations/create/ — form to add new conversation."""
    if request.method == 'POST':
        service = _get_service()
        service.create(
            client_name=request.POST['client_name'],
            operator_name=request.POST['operator_name'],
            subject=request.POST['subject'],
            status=request.POST['status'],
            created_at=request.POST['created_at'],
        )
        return redirect('conversation_list')

    return render(request, 'conversations/form.html', {'title': 'New Conversation'})


def conversation_edit(request, pk):
    """GET/POST /conversations/<pk>/edit/ — form to edit conversation."""
    service = _get_service()
    conversation = service.get_by_id(pk)

    if conversation is None:
        return redirect('conversation_list')

    if request.method == 'POST':
        service.update(
            conversation_id=pk,
            client_name=request.POST['client_name'],
            operator_name=request.POST['operator_name'],
            subject=request.POST['subject'],
            status=request.POST['status'],
            created_at=request.POST['created_at'],
        )
        return redirect('conversation_list')

    return render(request, 'conversations/form.html', {
        'title': 'Edit Conversation',
        'conversation': conversation,
    })


def conversation_delete(request, pk):
    """GET/POST /conversations/<pk>/delete/ — confirm and delete."""
    service = _get_service()
    conversation = service.get_by_id(pk)

    if conversation is None:
        return redirect('conversation_list')

    if request.method == 'POST':
        service.delete(pk)
        return redirect('conversation_list')

    return render(request, 'conversations/delete.html', {'conversation': conversation})
