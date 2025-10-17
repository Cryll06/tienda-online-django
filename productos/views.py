from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

# Create your views here.
def pagina_principal(request):
    """
    Esta vista ahora solo necesita pasar todas las categorías.
    Accederemos a los productos de cada categoría directamente desde la plantilla.
    """
    categorias = Categoria.objects.all()
    contexto = {'categorias': categorias}
    return render(request, 'principal.html', contexto)

def pagina_por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria)
    categorias_nav = Categoria.objects.all() # Para el navbar
    contexto = {'productos': productos, 'categoria': categoria, 'categorias_nav': categorias_nav}
    return render(request, 'por_categoria.html', contexto)

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    contexto = {'producto': producto}
    return render(request, 'detalle_producto.html', contexto)