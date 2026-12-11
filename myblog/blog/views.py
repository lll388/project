from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse
from .models import Category,Post,Comment 
from django.views.generic import DetailView,ListView,CreateView,DeleteView,UpdateView
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q,Count
from django.urls import reverse_lazy
from .forms import PostForm,CommentForm,SearchForm
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required 
from django.views.decorators.http import require_POST
from django.utils.http import urlencode
#嵌入类
class AuthorRequiredMixin(UserPassesTestMixin):
        def test_func(self):
            return  self.get_object().author==self.request.user

class PostListView(ListView):
    model=Post
    context_object_name='posts'
    paginate_by=5

    def get_queryset(self):
        queryset=(
            Post.objects.filter(is_published=True).select_related('author','category')
        )
        self.search_form=SearchForm(self.request.GET)
        if self.search_form.is_valid():
            q=self.search_form.cleaned_data["q"].strip()
            if q:
                queryset=queryset.filter(
                    Q(title__icontains=q)|Q(content__icontains=q)
                )
        return queryset
    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        context['categories']=Category.objects.all()
        context['search_form']=self.search_form
        params=self.request.GET.copy()
        params.pop('page',None)
        context['query_string']=params.urlencode()+'&' if params else ""
        return context

class PostDetailView(DetailView):
    model=Post
    context_object_name='post'
    def get_queryset(self):
        queryset=Post.objects.select_related('author','category')
        if self.request.user.is_authenticated:
            return queryset.filter(
                Q(is_published=True)|Q(author=self.request.user)
            )
        return queryset.filter(is_published=True)
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['comment_form']=CommentForm()
        context['comments']=self.object.comments.select_related('author')
        return context

class CategoryPostListView(PostListView):
    def get_queryset(self):
        self.category=get_object_or_404(Category,pk=self.kwargs['pk'])
        return super().get_queryset().filter(category=self.category)
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['category']=self.category
        return context

class MyPostListView(LoginRequiredMixin,ListView):
    model=Post
    context_object_name='posts'
    template_name='blog/my_posts.html'
    def get_queryset(self):
        return Post.objects.filter(author=self.request.user).select_related('category')
#操作类
class PostCreateView(LoginRequiredMixin,SuccessMessageMixin,CreateView):
    model=Post
    form_class=PostForm
    success_message="文章已经保存"
    def form_valid(self,form):
        form.instance.author=self.request.user
        return super().form_valid(form)

class  PostUpdateView(LoginRequiredMixin,AuthorRequiredMixin,SuccessMessageMixin,UpdateView):
    model=Post
    form_class=PostForm
    success_message="文章已经更新"
class PostDeleteView(LoginRequiredMixin,AuthorRequiredMixin,DeleteView):
    model=Post
    success_url=reverse_lazy("blog:post_list")
#注册
def register(request):
    if request.user.is_authenticated:
        return redirect('blog:post_list')
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('blog:post_list')
    else:
         form=UserCreationForm()
    return render(request,'blog/register.html',{"form":form})
#评论
@login_required
@require_POST
def add_comment(request,pk):
    post=get_object_or_404(Post,pk=pk,is_published=True)
    form=CommentForm(request.POST)
    if form.is_valid():
        comment=form.save(commit=False)
        comment.post=post
        comment.author=request.user
        comment.save()
        messages.success(request,'评论已发布')
    else:
        messages.error(request, "评论内容不能为空,且不能超过 1000 个字符。")
    return redirect(post.get_absolute_url()+"#comments")

class CommentDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model=Comment

    def test_func(self):
        comment=self.get_object()
        user=self.request.user
        return user==comment.author or user==comment.post.author
    def get_success_url(self):
        return self.object.post.get_absolute_url()+"#comments"
    
# Create your views here.
