from django.shortcuts import render
from django.http import JsonResponse
from .bfs_vuelos import buscar_solucion_BFS, CONEXIONES

def buscar_vuelos(request):
    ciudades = sorted(CONEXIONES.keys())
    context = {
        'ciudades': ciudades,
    }
    return render(request, 'buscar.html', context)

def resultado_vuelos(request):
    if request.method == 'POST':
        origen = request.POST.get('origen')
        destino = request.POST.get('destino')
        
        if not origen or not destino:
            return render(request, 'resultado.html', {
                'error': 'Por favor selecciona origen y destino'
            })
        
        if origen == destino:
            return render(request, 'resultado.html', {
                'error': 'El origen y destino no pueden ser iguales'
            })
        
        if origen not in CONEXIONES:
            return render(request, 'resultado.html', {
                'error': f'Origen "{origen}" no existe'
            })
        
        if destino not in CONEXIONES:
            return render(request, 'resultado.html', {
                'error': f'Destino "{destino}" no existe'
            })
        
        try:
            nodo_solucion = buscar_solucion_BFS(CONEXIONES, origen, destino)
            
            if nodo_solucion is None:
                return render(request, 'resultado.html', {
                    'error': f'No hay ruta disponible de {origen} a {destino}',
                    'origen': origen,
                    'destino': destino,
                })
            
            # Construir la ruta desde el nodo solución
            resultado = []
            nodo = nodo_solucion
            while nodo.get_padre() is not None:
                resultado.append(nodo.get_datos())
                nodo = nodo.get_padre()
            resultado.append(origen)
            resultado.reverse()
            
            context = {
                'origen': origen,
                'destino': destino,
                'ruta': resultado,
                'distancia': len(resultado) - 1,
            }
            return render(request, 'resultado.html', context)
        
        except Exception as e:
            return render(request, 'resultado.html', {
                'error': f'Error en la búsqueda: {str(e)}'
            })
    
    return render(request, 'resultado.html', {
        'error': 'Método no permitido'
    })
