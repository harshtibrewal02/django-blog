from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from .models import Blog, Category

# Create your views here.
def posts_by_category(request, category_id):
    posts = Blog.objects.filter(status='published', category=category_id)
    try:
        category = Category.objects.get(pk=category_id)
    except:
        # redirect to home page
        return redirect('home')
    # category = get_object_or_404(Category, pk=category_id)
    # Use get_object_or_404, when u want to show 404 error page
    context = {
        'posts' : posts,
        'category' : category,
    }
    return render(request, 'posts_by_category.html', context)