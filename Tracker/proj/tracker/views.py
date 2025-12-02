from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from django.views.generic import DetailView, TemplateView
from .forms import SignUpForm,GoalHabitCreateForm,TimeHabitCreateForm
from .models import TimeHabit,GoalHabit
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login
from django.utils import timezone
# Create your views here.


class TimeHabitCreate(LoginRequiredMixin,CreateView):
    model = TimeHabit
    form_class = TimeHabitCreateForm
    template_name = 'tracker/time_habit_create.html'
    success_url = reverse_lazy('index')
    

    def form_valid(self, form):
        habit = form.save(commit=False)
        habit.user = self.request.user
        habit.save()
        form.save_m2m()  # Сохраняем связь многие ко многим
        return super().form_valid(form)
    
class TimeHabitUpdate(UpdateView):
    model = TimeHabit
    pk_url_kwarg = 'habit_id'
    template_name = "tracker/time_habit_confirm_update.html"
    fields = [
        'title',
        'description',
        'tags', 'target_duration',
        'start_date',
        'end_date'
    ]
    success_url = reverse_lazy('profile')

class TimeHabitDetail(DetailView):
    model = TimeHabit
    pk_url_kwarg = 'habit_id'
    template_name = "tracker/time_habit_detail.html"

class GoalHabitDetail(DetailView):
    model = GoalHabit
    pk_url_kwarg = 'habit_id'
    template_name = "tracker/goal_habit_detail.html"

class GoalHabitCreate(LoginRequiredMixin,CreateView):
    model = GoalHabit
    form_class = GoalHabitCreateForm
    template_name = 'tracker/goal_habit_create.html'
    success_url = reverse_lazy('index')
    

    def form_valid(self, form):
        habit = form.save(commit=False)
        habit.user = self.request.user
        habit.save()
        form.save_m2m()  # Сохраняем связь многие ко многим
        return super().form_valid(form)


class TimeHabitDelete(DeleteView):
    model = TimeHabit
    template_name = "tracker/time_habit_confirm_delete.html"
    pk_url_kwarg = 'habit_id'
    success_url = reverse_lazy('profile')

class GoalHabitDelete(DeleteView):
    model = GoalHabit
    template_name = "tracker/goal_habit_confirm_delete.html"
    pk_url_kwarg = 'habit_id'
    success_url = reverse_lazy('profile')


    
class Profile(LoginRequiredMixin, TemplateView):
    template_name = 'tracker/profile.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        # Получаем QuerySet и преобразуем в список
        time_habits = TimeHabit.objects.filter(user=user)
        context['time_habits'] = time_habits

        goal_habits = GoalHabit.objects.filter(user=user)
        context['goal_habits'] = goal_habits

        
        # Преобразуем QuerySet в список для JSON сериализации
        context['timeHab_titles'] = list(time_habits.values_list('title', flat=True))
        context['goalHab_titles'] = list(goal_habits.values_list('title', flat=True))
        
        durations_in_minutes = []
        for duration in time_habits.values_list('target_duration', flat=True):
            if duration:
                # total_seconds() возвращает float, делим на 60 для минут
                minutes = duration.total_seconds() / 60
                durations_in_minutes.append(minutes)
            else:
                durations_in_minutes.append(0)
        
        context['time_dur'] = durations_in_minutes
        
        print(context['timeHab_titles']) 
        print(context['time_dur']) # Для дебага
        return context

class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = "tracker/signup.html"
    success_url = reverse_lazy('habit_create')  # куда редирект после успешной регистрации

    def form_valid(self, form):
        user = form.save()
        # сразу залогинить пользователя после регистрации
        login(self.request, user)
        return super().form_valid(form)
    


def TimeHabitFinish(request, habit_id):
    if request.method == "POST":
        habit = get_object_or_404(TimeHabit, id=habit_id)
        habit.is_completed = True
        habit.completed_date = timezone.localdate()
        habit.save()
    
    
    return redirect("time_habit_detail", habit_id=habit_id)  
    
def index(request):
    return HttpResponse('<a href="profile">профиль</a>')