from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Post, Comment, Category


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model  = User
        fields = ('username', 'email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-input'})


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-input'})


class PostForm(forms.ModelForm):
    class Meta:
        model  = Post
        fields = ('title', 'category', 'cover', 'excerpt', 'body', 'status')
        widgets = {
            'title':    forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Post title...'}),
            'excerpt':  forms.Textarea(attrs={'class': 'form-input', 'rows': 3, 'placeholder': 'Short summary...'}),
            'body':     forms.Textarea(attrs={'class': 'form-input form-textarea', 'rows': 16, 'placeholder': 'Write your post...'}),
            'category': forms.Select(attrs={'class': 'form-input'}),
            'status':   forms.Select(attrs={'class': 'form-input'}),
            'cover':    forms.ClearableFileInput(attrs={'class': 'form-file'}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model  = Comment
        fields = ('body',)
        widgets = {
            'body': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 4,
                'placeholder': 'Share your thoughts...',
            }),
        }
        labels = {'body': ''}
