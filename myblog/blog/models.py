from django.db import models
from django.conf import settings

class Category(models.Model):
    name=models.CharField('分类名',max_length=200,unique=True)

    class Meta:
        verbose_name='分类'
        verbose_name_plural='分类'
        ordering=['name']
    def __str__(self):
        return self.name
class Post(models.Model):
    title=models.CharField('标题',max_length=200)
    context=models.TextField('正文')
    author=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts',
        verbose_name='作者'
)
    category=models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posts',
        verbose_name='分类',
    )
    is_published=models.BooleanField('是否发布',default=False)
    created_at=models.DateTimeField('创建时间 ',auto_now_add=True)
    upadted_at=models.DateTimeField('更新时间',auto_now=True)
    class Meta :
        verbose_name='文章'
        verbose_name_plural='文章 '
        ordering=['-created_at']
    def __str__(self):
        return self.title
class Comment(models.Model):
    post=models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='评论',
    )
    author=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='评论人',
    )
    content=models.TextField('评论')
    created_at=models.DateTimeField('评论时间',auto_now_add=True)
    class Meta:
        verbose_name='评论'
        verbose_name_plural='评论'
        ordering=['created_at']
    def __str__(self):
        return f'{self.author} 评论了 {self.post}'
# Create your models here.
