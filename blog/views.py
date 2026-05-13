from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.core.paginator import Paginator

from .models import Post, Category, Comment
from .forms import RegisterForm, LoginForm, PostForm, CommentForm


# ── Public Views ─────────────────────────────────────────────────────────────

def post_list(request):
    """Home page — published posts with search and category filter."""
    posts = Post.objects.filter(status=Post.STATUS_PUBLISHED).select_related('author', 'category')

    query    = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()

    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(body__icontains=query)  |
            Q(excerpt__icontains=query)
        )

    if category:
        posts = posts.filter(category__slug=category)

    paginator = Paginator(posts, 6)
    page      = request.GET.get('page')
    posts     = paginator.get_page(page)

    categories = Category.objects.annotate(post_count=Count('posts')).filter(post_count__gt=0)
    featured   = Post.objects.filter(status=Post.STATUS_PUBLISHED).select_related('author').first()

    return render(request, 'blog/post_list.html', {
        'posts':      posts,
        'categories': categories,
        'query':      query,
        'active_cat': category,
        'featured':   featured,
    })


def post_detail(request, slug):
    """Single post page with comments."""
    post = get_object_or_404(Post, slug=slug, status=Post.STATUS_PUBLISHED)
    comments = post.comments.filter(is_approved=True)
    form = CommentForm()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.warning(request, 'Please log in to leave a comment.')
            return redirect('login')
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post   = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment posted!')
            return redirect('post_detail', slug=slug)

    related = Post.objects.filter(
        status=Post.STATUS_PUBLISHED,
        category=post.category
    ).exclude(pk=post.pk)[:3]

    return render(request, 'blog/post_detail.html', {
        'post':     post,
        'comments': comments,
        'form':     form,
        'related':  related,
    })


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts    = Post.objects.filter(status=Post.STATUS_PUBLISHED, category=category).select_related('author')
    paginator = Paginator(posts, 6)
    posts     = paginator.get_page(request.GET.get('page'))
    return render(request, 'blog/category_detail.html', {
        'category': category,
        'posts':    posts,
    })


# ── Auth Views ────────────────────────────────────────────────────────────────

def register_view(request):
    if request.user.is_authenticated:
        return redirect('post_list')
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f'Welcome, {user.username}!')
        return redirect('post_list')
    return render(request, 'blog/auth.html', {'form': form, 'mode': 'register'})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('post_list')
    form = LoginForm(request, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        messages.success(request, 'Logged in successfully.')
        return redirect(request.GET.get('next', 'post_list'))
    return render(request, 'blog/auth.html', {'form': form, 'mode': 'login'})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('post_list')


# ── Author / Dashboard Views ──────────────────────────────────────────────────

@login_required
def dashboard(request):
    """Author's post management dashboard."""
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'blog/dashboard.html', {'posts': posts})


@login_required
def post_create(request):
    form = PostForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        messages.success(request, 'Post created successfully!')
        return redirect('post_detail', slug=post.slug)
    return render(request, 'blog/post_form.html', {'form': form, 'mode': 'create'})


@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    form = PostForm(request.POST or None, request.FILES or None, instance=post)
    if form.is_valid():
        form.save()
        messages.success(request, 'Post updated successfully!')
        return redirect('post_detail', slug=post.slug)
    return render(request, 'blog/post_form.html', {'form': form, 'mode': 'edit', 'post': post})


@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted.')
        return redirect('dashboard')
    return render(request, 'blog/post_confirm_delete.html', {'post': post})
