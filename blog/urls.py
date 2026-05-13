from django.urls import path
from . import views

urlpatterns = [
    # Public
    path('',                        views.post_list,     name='post_list'),
    path('post/<slug:slug>/',       views.post_detail,   name='post_detail'),
    path('category/<slug:slug>/',   views.category_detail, name='category_detail'),

    # Auth
    path('register/',               views.register_view, name='register'),
    path('login/',                  views.login_view,    name='login'),
    path('logout/',                 views.logout_view,   name='logout'),

    # Dashboard / CRUD
    path('dashboard/',              views.dashboard,     name='dashboard'),
    path('post/new/',               views.post_create,   name='post_create'),
    path('post/<slug:slug>/edit/',  views.post_edit,     name='post_edit'),
    path('post/<slug:slug>/delete/', views.post_delete,  name='post_delete'),
]
