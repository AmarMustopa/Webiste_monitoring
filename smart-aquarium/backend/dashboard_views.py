from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='/login/')
def dashboard_view(request):
    """Render dashboard HTML page"""
    return render(request, 'dashboard.html')
