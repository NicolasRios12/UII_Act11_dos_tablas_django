from django.shortcuts import render, get_object_or_404, redirect
from .models import clientes
from .forms import clientesForm

def listar_clientes(request):
    cliente = clientes.objects.all()
    return render(request, 'listar_clientes.html', {'cliente': cliente})  # Cambiado a 'cliente'

def detalle_clientes(request, artista_id):
    cliente = get_object_or_404(clientes, id=artista_id)
    return render(request, 'detalle_clientes.html', {'clientes': cliente})

def crear_clientes(request):
    if request.method == 'POST':
        form = clientesForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_reservaciones:listar_clientes')
    else:
        form = clientesForm()
    return render(request, 'formulario_clientes.html', {'form': form, 'titulo': 'Crear Cliente'})

def editar_clientes(request, clientes_id):
    cliente = get_object_or_404(clientes, id=clientes_id)
    if request.method == 'POST':
        form = clientesForm(request.POST, request.FILES, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect('app_reservaciones:detalle_clientes', artista_id=cliente.id)  # Corregido parámetro
    else:
        form = clientesForm(instance=cliente)  # Corregido: instance=cliente
    return render(request, 'formulario_clientes.html', {'form': form, 'titulo': 'Editar Cliente'})  # Corregido template

def borrar_clientes(request, artista_id):
    cliente = get_object_or_404(clientes, id=artista_id)
    if request.method == 'POST':
        cliente.delete()  # Corregido: cliente.delete()
        return redirect('app_reservaciones:listar_clientes')
    return render(request, 'confirmar_borrar.html', {'clientes': cliente})