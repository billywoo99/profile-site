from django.shortcuts import render, redirect
from .models import Comment
from .forms import CommentForm


def hello(request):
    """profile view."""
    return render(request, "hello.html")


def about(request):
    """About view with comment form and display."""
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('about')  # Redirect after successful submission
    else:
        form = CommentForm()
    
    # Get all comments, ordered by most recent first
    comments = Comment.objects.all()
    
    context = {
        'form': form,
        'comments': comments,
    }
    return render(request, "about.html", context)
