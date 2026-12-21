from django.contrib import admin
from django.urls import path
from alumnos_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login', views.login),
    path('logout', views.logout),
    path('alumno/crear', views.crear_alumno),
    path('alumnos', views.listar_alumnos),
    path('alumno/<int:id>/asignaturas', views.asignaturas_de_alumno),
    path('alumno/modificar/<int:id>', views.modificar_alumno),
    path('alumno/eliminar/<int:id>', views.eliminar_alumno),
    path('asignatura/crear', views.crear_asignatura),
    path('asignaturas', views.listar_asignaturas),
    path('asignatura/modificar/<int:id>', views.modificar_asignatura),
    path('asignatura/eliminar/<int:id>', views.eliminar_asignatura),
]