from django import forms
from .models import Post,Comment

class PostForm(forms.ModelForm):
    class Meta:
        model=Post
        fields=['title','category','content','is_published']
        widgets={
            'title':forms.TextInput(attrs={'placeholder':'请输入标题'}),
            'content':forms.Textarea(attrs={'rows':12}),
        }
    def clean_title(self):
        title=self.cleaned_data['title'].strip()
        if len(title)<2:
            raise forms.ValidationError('标题至少需要两个字符')
        return title  
class CommentForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=['content']
        widgets={
            'content':forms.Textarea(attrs={'rows':4,'placeholder':"发表你的感想..."}) ,
                          }
    def clean_content(self):
        content=self.cleaned_data['content'].strip()
        if len(content)>1000:
            raise forms.ValidationError("评论不能超过1000个字符")
        return content  
class SearchForm(forms.Form):
    q=forms.CharField(
        label='搜索',
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'placeholder':"搜索文章..."}),
        
    )  