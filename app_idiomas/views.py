from django.shortcuts import render, redirect, get_object_or_404
from .models import Idioma

# Listar estudiantes
def index(request):
    idiomas = Idioma.objects.all()
    return render(request, 'ver_idiomas.html', {'idiomas': idiomas})

# Ver estudiante (opcional, puedes usarlo si quieres detalle)
def ver_idiomas(request, id):
    idioma = get_object_or_404(Idioma, id=id)
    return render(request, 'ver_idiomas.html', {'idioma': idioma})

# Agregar estudiante
def agregar_idioma(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        nivel = request.POST['nivel']
        region = request.POST['region']
        descripcion = request.POST['descripcion']
        Idioma.objects.create(nombre=nombre, nivel=nivel, region=region, descripcion=descripcion)
        return redirect('index')
    return render(request, 'agregar_idioma.html')

# Editar estudiante
def editar_idioma(request, id):
    idioma = get_object_or_404(Idioma, id=id)
    if request.method == 'POST':
        idioma.nombre = request.POST['nombre']
        idioma.nivel = request.POST['nivel']
        idioma.region = request.POST['region']
        idioma.descripcion = request.POST['descripcion']
        idioma.save()
        return redirect('index')
    return render(request, 'editar_idioma.html', {'idioma': idioma})

# Borrar estudiante
def borrar_idioma(request, id):
    idioma = get_object_or_404(Idioma, id=id)
    if request.method == 'POST':
        idioma.delete()
        return redirect('index')
    return render(request, 'borrar_idioma.html', {'idioma': idioma})