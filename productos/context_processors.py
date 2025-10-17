from .models import Categoria

def menu_categorias(request):
    """
    Este procesador de contexto hace que la lista de todas las categorías
    esté disponible en todas las plantillas del sitio.
    """
    categorias = Categoria.objects.all()
    return {'categorias_menu': categorias}