from django.shortcuts import render

def alunosList(request):
    return render(request, 'alunos/list.html')

def alunosCreat(request):
    return render(request, 'alunos/creat.html')

def alunosDetail(request):
    return render(request, 'alunos/detail.html')

def alunosUpdate(request):
    return render(request, 'alunos/update.html')