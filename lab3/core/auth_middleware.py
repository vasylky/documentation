"""Middleware: blocks all routes except the landing page and login for
unauthenticated users."""

from django.shortcuts import redirect


PUBLIC_PATHS = ('/', '/login/', '/logout/')
PUBLIC_PREFIXES = ('/static/', '/admin/')


class LoginRequiredMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.session.get('logged_in'):
            return self.get_response(request)

        path = request.path
        if path in PUBLIC_PATHS or any(path.startswith(p) for p in PUBLIC_PREFIXES):
            return self.get_response(request)

        return redirect('/')
