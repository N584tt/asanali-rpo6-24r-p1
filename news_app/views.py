from django.shortcuts import render, get_object_or_404
from .models import Post, Category, Add
from django.db.models import Q

def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all().order_by('-created_at')[:6]
    adds = Add.objects.order_by('?')[:4]
    context = {'hot_posts':hot_posts,'posts':posts, 'adds':adds}
    return render(request, 'index.html' , context)

def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    adds = Add.objects.order_by('?')[:3]
    posts = Post.objects.filter(category=category).order_by('-created_at')
    context = {'category':category, 'posts':posts, 'adds':adds}
    return render(request, 'news-by-category.html', context)


def search_page(request):
    adds = Add.objects.order_by('?')[:2]
    context = {'adds': adds}
    return render(request, 'search.html', context)


def search_results(request):
    query = request.GET.get('q')
    adds = Add.objects.order_by('?')[:3]
    results = []
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    context = {'query':query, 'results':results, 'adds': adds}
    return render(request, 'search-results.html', context)


def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)
    adds = Add.objects.order_by('?')[:3]
    context = {
         'post': post,
         'adds': adds
    }
    return render(request, 'read-news.html', context)


def all_news_page(request):
    posts = Post.objects.order_by('-created_at')
    adds = Add.objects.order_by('?')[:3]
    context = {'posts': posts, 'adds': adds}
    return render(request, 'all-news-view.html', context)
