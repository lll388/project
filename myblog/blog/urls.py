from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
app_name='blog'
urlpatterns=[
    path('',views.PostListView.as_view(),name='post_list'),
    path('post/<int:pk>',views.PostDetailView.as_view(),name='post_detail'),
    path('category/<int:pk>',views.CategoryPostListView.as_view(),name='category_posts'),
    path('post/new/',views.PostCreateView.as_view(),name='post_create'),
    path("post/<int:pk>/edit/",views.PostUpdateView.as_view(),name='post_update'),
    path("post/<int:pk>/delete/", views.PostDeleteView.as_view(), name="post_delete"),
    path('login/',auth_views.LoginView.as_view(template_name='blog/login.html'),name='login'),
    path('logout/',auth_views.LogoutView.as_view(),name='logout'),
    path("register/",views.register,name='register'),
    path('my/',views.MyPostListView.as_view(),name='my_posts'),
    path("post/<int:pk>/comment",views.add_comment,name='add_comment'),
    path('comment/<int:pk>/delete',views.CommentDeleteView.as_view(),name="comment_delete"),

]
