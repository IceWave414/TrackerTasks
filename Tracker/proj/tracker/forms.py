from django import forms
from .models import Tag,TimeHabit,User, GoalHabit
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

class TimeHabitCreateForm(forms.ModelForm):
    class Meta:
        model = TimeHabit
        fields = ['title', 'description', 'tags', 'target_duration','start_date','end_date']
        widgets = {
            'tags': forms.CheckboxSelectMultiple,
        }
        
class GoalHabitCreateForm(forms.ModelForm):
    class Meta:
        model = GoalHabit
        fields = ['title', 'description', 'tags', 'start_date','end_date']
        widgets = {
            'tags': forms.CheckboxSelectMultiple,
        }
        

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "password1", "password2")
        # Можно добавить email, если хочешь:
        # fields = ("username", "email", "password1", "password2")