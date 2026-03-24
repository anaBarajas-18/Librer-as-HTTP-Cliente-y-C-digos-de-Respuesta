from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .utils.api_client import APIClient

api_client = APIClient()

@csrf_exempt
def consulta_api(request):
    """
    Vista que maneja las consultas a la API de Países
    """
    resultado = None
    status_code = None
    mensaje_usuario = None
    datos = None
    error_ocurrido = False
    
    if request.method == 'POST':
        pais_nombre = request.POST.get('pais_nombre', '').strip()
        
        if pais_nombre:
            # Realizar la consulta a la API
            respuesta = api_client.consultar_pais(pais_nombre)
            
            resultado = respuesta
            status_code = respuesta['status_code']
            mensaje_usuario = respuesta['mensaje']
            
            if respuesta['success']:
                datos = respuesta['data']
                error_ocurrido = False
            else:
                error_ocurrido = True
        else:
            mensaje_usuario = 'Por favor, ingresa el nombre de un país'
            error_ocurrido = True
    
    context = {
        'resultado': resultado,
        'status_code': status_code,
        'mensaje_usuario': mensaje_usuario,
        'datos': datos,
        'error_ocurrido': error_ocurrido,
    }
    
    return render(request, 'api_app/index.html', context)