from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import TaskList, TaskCreate, TaskUpdate, TaskDelete, CustomLoginView, register_view

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    # Use POST-only logout or fallback to GET depending on Django version.
    # In Django 5.x, LogoutView defaults to POST. We can override if needed, but best practice is a form making POST request.
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('register/', register_view, name='register'),

    path('', TaskList.as_view(), name='task_list'),
    path('task/create/', TaskCreate.as_view(), name='task_create'),
    path('task/update/<int:pk>/', TaskUpdate.as_view(), name='task_update'),
    path('task/delete/<int:pk>/', TaskDelete.as_view(), name='task_delete'),
]
