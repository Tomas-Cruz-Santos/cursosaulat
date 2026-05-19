from django import views
from django import path 

urlpatterns = [
    path(
        "aluno=path/<int: aluno_id>/",
        views.aluno_view, 
        name = "aluno_view"
    ),
    path("novo-curso", views.novo_curso, name="novo-curso"),
    path("edita-curso/<int", views.novo_curso, name = "novo-curso")
]