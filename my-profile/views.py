from django.shortcuts import render


def hello(request):
    """Simple hello world view."""
    return render(request, "hello.html")
