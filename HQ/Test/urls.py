from django.urls import path
from . import views

urlpatterns = [
    path('notes/', views.DogListCreate.as_view(), name='note-list'),
    path('notes/delete/<int:pk>', views.DogDelete.as_view(), name='delete-note'),
]
