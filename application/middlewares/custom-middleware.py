# myapp/middleware.py

import datetime

class SimpleLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        # One-time configuration and initialization

    def __call__(self, request):
        # Code executed before the view (for every request)
        print(f"[{datetime.datetime.now()}] Request Path: {request.path}")

        response = self.get_response(request)

        # Code executed after the view
        print(f"[{datetime.datetime.now()}] Response Status: {response.status_code}")

        return response



MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    # ... other default middlewares
    'myapp.middleware.SimpleLoggingMiddleware',  # 👈 Add here
]
