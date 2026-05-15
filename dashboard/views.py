"""Views for the customer dashboard landing page."""
from django.shortcuts import render


def index(request):
    """Render the Milestone 1 placeholder dashboard."""
    return render(request, "dashboard/index.html")
