from django import forms
from .models import BlogPost


class NewPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        labels = {'title': '标题', 'text': '正文'}
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': '给这篇文章起个标题'}),
            'text': forms.Textarea(attrs={'placeholder': '写下你想分享的内容…', 'rows': 14}),
        }


class EditPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        labels = {'title': '标题', 'text': '正文'}
        widgets = {
            'text': forms.Textarea(attrs={'rows': 14}),
        }
