from django.urls import path
from .views import alunosList, alunosCreat, alunosDetail, alunosUpdate

app_name = 'alunos'

urlpatterns = [
    path('', alunosList, name = 'list'),
    path('create/', alunosCreat, name = 'create'),
    path('detail/', alunosDetail, name = 'detail'),
    path('update/', alunosUpdate, name = 'update'),
]