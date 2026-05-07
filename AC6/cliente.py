import requests
import json

class Cliente:
    """Clase encargada de hacer las requests al servidor"""

    def __init__(self, host: str, port: int, usuario: str):
        """Se inicializa con un host, port y usuario"""
        self.base_url = f"{host}:{port}"
        self.usuario = usuario

    def get_controles(self) -> tuple[int, list]:
        response = requests.get("http://localhost:5000/controles")
        estado = response.estado
        if estado==200:
            lista_controles = response.json()
        else:
            lista_controles = []
        return (estado, lista_controles) [cite: 48]
            

    def get_preguntas_control(self, nombre_control: str) -> tuple[int, dict]:
        response = requests.get(f"http://localhost:4444/controles/{nombre_control}")
        status_code = response.status_code
        data = response.json()
        return (status_code, data)

    def post_respuestas_control(
            self,
            nombre_control: str,
            respuestas: list[int],
            alumno: str
        ) -> tuple[int, dict]:
        """
        Envía las respuestas el servidor a través de un requests POST.
        El post debe enviar las respuestas a través del body, y el 
        nombre del alumno en la url rel request
        """
        pass