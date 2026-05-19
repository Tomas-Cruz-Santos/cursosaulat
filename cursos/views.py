from django.shortcuts import render
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
]

def cursos_view(request) :
    context = {
        'cursos' : Curso.objects.all()
    }

    return render(request,'cursos.html', {'cursos' : context})

def aluno_view(request, aluno_id) :
    aluno = Aluno.objects.get(id_aluno=aluno)
    

def novo_curso(request):
    form = CursoForm(request.POST or None)

    if request.POST:
        if form.is_valid:
            form.save()
            return redirect("cursos")

    context = {'form' : form}
    return render(request, "cursos/novo-curso", context)

def edita_curso(request, curso_id) :
    curso = Curso.objects.get(id_curso=curso)
    form = CursoForm(request.POST or None, instance=curso)

    if request.POST:
        if form.is_valid :
            form.save()
            return render()