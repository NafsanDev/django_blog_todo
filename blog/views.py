from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from blog.forms import CommentForm
from .models import Category, Comment, Post
from django.db.models import Count

# Create your views here.
def index(request):
    #posts = Post.objects.all().order_by('-created_at')
    posts = Post.objects.annotate(comment_count=Count('comments')).order_by('-created_at')
    context = {
        'posts' : posts
    }
    return render(request, 'blog/index.html', context)

def blogdetail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    category = get_object_or_404(Category, id=post.id)
    comment_count = post.comments.count()
    form = CommentForm()
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = Comment(
                author=form.cleaned_data["author"],
                body=form.cleaned_data["body"],
                post=post,
            )
            comment.save()
            return HttpResponseRedirect(request.path_info)
        
    comments = Comment.objects.filter(post=post)
    context = {
        'post' : post,
        'category' : category,
        'comment_count' : comment_count,
        'comments' : comments,
        'form' : CommentForm()
    }
    return render(request, 'blog/detail.html', context)

def allcategory(request):
    categories = Category.objects.prefetch_related('posts').all()
    context = {
        "categories": categories
    }
    return render(request, "blog/category.html", context)

def category_detail(request, name):
    category = get_object_or_404(Category, name=name.capitalize())
    posts = category.posts.all()
    context = {
        "category": category,
        "posts" : posts
    }
    return render(request, "blog/category_detail.html", context)
