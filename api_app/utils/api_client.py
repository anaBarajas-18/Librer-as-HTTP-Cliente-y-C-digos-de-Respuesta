import requests
import logging

logger = logging.getLogger(__name__)

class APIClient:
    """Cliente para consumir APIs externas"""
    
    def __init__(self):
        self.timeout = 10
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def consultar_pais(self, nombre):
        """
        Consulta información de un país usando RestCountries API
        """
        try:
            url = f"https://restcountries.com/v3.1/name/{nombre.lower()}"
            response = self.session.get(url, timeout=self.timeout)
            
            # Manejo de códigos de respuesta
            if response.status_code == 200:
                datos = response.json()
                if datos and len(datos) > 0:
                    pais = datos[0]  # Tomar el primer resultado
                    return {
                        'success': True,
                        'status_code': response.status_code,
                        'data': {
                            'nombre': pais.get('name', {}).get('common', 'N/A'),
                            'nombre_oficial': pais.get('name', {}).get('official', 'N/A'),
                            'capital': pais.get('capital', ['N/A'])[0],
                            'region': pais.get('region', 'N/A'),
                            'subregion': pais.get('subregion', 'N/A'),
                            'poblacion': f"{pais.get('population', 0):,}",
                            'area': f"{pais.get('area', 0):,}",
                            'idiomas': list(pais.get('languages', {}).values())[:3],
                            'monedas': list(pais.get('currencies', {}).keys())[:3],
                            'bandera': pais.get('flags', {}).get('png', ''),
                            'mapa': pais.get('maps', {}).get('googleMaps', ''),
                            'continente': pais.get('continents', ['N/A'])[0]
                        },
                        'mensaje': 'País encontrado exitosamente'
                    }
                else:
                    return {
                        'success': False,
                        'status_code': 404,
                        'data': None,
                        'mensaje': 'No se encontró información para este país'
                    }
            elif response.status_code == 404:
                return {
                    'success': False,
                    'status_code': 404,
                    'data': None,
                    'mensaje': f'No se encontró el país "{nombre}". Verifica el nombre e intenta de nuevo.'
                }
            elif response.status_code == 500:
                return {
                    'success': False,
                    'status_code': 500,
                    'data': None,
                    'mensaje': 'Error interno en el servidor de la API. Por favor, intenta más tarde.'
                }
            elif response.status_code == 429:
                return {
                    'success': False,
                    'status_code': 429,
                    'data': None,
                    'mensaje': 'Demasiadas solicitudes. Por favor, espera un momento antes de intentar de nuevo.'
                }
            else:
                return {
                    'success': False,
                    'status_code': response.status_code,
                    'data': None,
                    'mensaje': f'Error inesperado. Código: {response.status_code}'
                }
                
        except requests.exceptions.Timeout:
            return {
                'success': False,
                'status_code': 408,
                'data': None,
                'mensaje': 'Tiempo de espera agotado. La API no respondió a tiempo.'
            }
        except requests.exceptions.ConnectionError:
            return {
                'success': False,
                'status_code': 503,
                'data': None,
                'mensaje': 'Error de conexión. Verifica tu conexión a internet.'
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'status_code': 500,
                'data': None,
                'mensaje': f'Error en la solicitud: {str(e)}'
            }
        except Exception as e:
            logger.error(f"Error inesperado: {str(e)}")
            return {
                'success': False,
                'status_code': 500,
                'data': None,
                'mensaje': f'Error inesperado: {str(e)}'
            }