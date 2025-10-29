from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto
from .forms import ProductoForm
from django.contrib import messages

def lista_productos(request):
    productos = Producto.objects.all().order_by('-fecha_creacion')
    
    # Búsqueda simple
    query = request.GET.get('q')
    if query:
        productos = productos.filter(nombre__icontains=query)
    
    return render(request, 'productos/lista_productos.html', {
        'productos': productos
    })

def agregar_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto agregado exitosamente!')
            return redirect('lista_productos')
    else:
        form = ProductoForm()
    
    return render(request, 'productos/agregar_producto.html', {'form': form})

def editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado exitosamente!')
            return redirect('lista_productos')
    else:
        form = ProductoForm(instance=producto)
    
    return render(request, 'productos/editar_producto.html', {'form': form})

def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado exitosamente!')
        return redirect('lista_productos')
    
    return render(request, 'productos/eliminar_producto.html', {'producto': producto})
