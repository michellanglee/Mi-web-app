from flask_restful import Resource

#Vamos a crear recursos - para nosotros poder crear recursos lo haremos atraves de clases y objetos
class HolaMundo( Resource):
    def get(self):
        return {'Hola': 'Mundo'}
#los recusos van a poder ejecutar dos acciones (metodos)

#Quiero que puedas acceder a este recurso por medio de tal ruta
#1. El recurso que a va a ejecutar
#2. La direccion de este recurso

#sera un recurso
class PantallaInico(Resource):
    def get(self):
        return {'Hola:' 'esto sera la pagina de inicio'}
class Despedida(Resource):
    def get(self):
        print("estp es un texto de prueba")
        return 'adios'
