import random
from django.http import JsonResponse

MESSAGES = [
    "Hello from Django!",
    "Keep building cool things!",
    "Today is a great day to code.",
    "Simplicity is the soul of efficiency.",
    "May your tests always pass.",
    "Coffee + Python + React = Magic.",
]


def random_number(request):
    """Return a random integer between 1 and 100."""
    return JsonResponse({"number": random.randint(1, 100)})


def random_message(request):
    """Return a random message from the predefined list."""
    return JsonResponse({"message": random.choice(MESSAGES)})
