from django.urls import path
from .views import TimeHabitCreate,SignUpView,GoalHabitCreate,Profile,TimeHabitDelete,TimeHabitUpdate,TimeHabitDetail, GoalHabitDelete,GoalHabitDetail
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    
    path('',views.index, name='index'),
    path('profile/time_habit_create/', TimeHabitCreate.as_view(), name = 'time_habit_create'),
    path('profile/goal_habit_create/', GoalHabitCreate.as_view(), name = 'goal_habit_create'),
    path('login/', auth_views.LoginView.as_view(template_name='tracker/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path("signup/", SignUpView.as_view(), name="signup"),
    path("profile/",Profile.as_view(), name="profile"),
    path('profile/time_habit/<int:habit_id>/delete/', TimeHabitDelete.as_view(), name='time_habit_delete'),
    path('profile/goal_habit/<int:habit_id>/delete/', GoalHabitDelete.as_view(), name='goal_habit_delete'),
    path('profile/time_habit/<int:habit_id>/update/', TimeHabitUpdate.as_view(), name='time_habit_update'),
    path('profile/goal_habit/<int:habit_id>/', GoalHabitDetail.as_view(), name='goal_habit_detail'),
    path("profile/time_habit/<int:habit_id>/finish/", views.TimeHabitFinish, name="finish_time_habit"),
    path('profile/time_habit/<int:habit_id>/', TimeHabitDetail.as_view(), name='time_habit_detail'),
]