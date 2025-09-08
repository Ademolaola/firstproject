from django.shortcuts import render, get_object_or_404, redirect
from .models import Article


# --- API VIEWS (Django REST Framework) ---
from rest_framework import viewsets
from .serializers import ArticleSerializer


# READ - List
def article_list(request):
    articles = Article.objects.all()
    return render(request, 'article/article_list.html', {'articles': articles})

# CREATE
def article_create(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        Article.objects.create(title=title, content=content)
        return redirect('article_list')
    return render(request, 'article/article_form.html')

# UPDATE
def article_update(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        article.title = request.POST['title']
        article.content = request.POST['content']
        article.save()
        return redirect('article_list')
    return render(request, 'article/article_form.html', {'article': article})

# DELETE
def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        article.delete()
        return redirect('article_list')
    return render(request, 'article/article_confirm_delete.html', {'article': article})




class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer