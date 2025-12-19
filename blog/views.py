from django.shortcuts import render, get_object_or_404
from .models import Post


def post_list(request):
    posts = Post.objects.select_related(
        'author',
        'author__profile'
    )

    return render(request, 'blog/post_list.html', {
        'posts': posts
    })


def post_detail(request, post_id):
    post = Post.objects.select_related(
        'author'
    ).prefetch_related(
        'comments__user',
        'tags'
    ).get(id=post_id)

    return render(request, 'blog/post_detail.html', {
        'post': post
    })


# Create your views here.
