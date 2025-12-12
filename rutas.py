#Las rutas de acceso a cada recurso
from recursos import *

#Tener el objeto api
def crear_rutas(api):
    api.add_resource(HolaMundo, '/hola')
    api.add_resource(PantallaInico, '/')
    api.add_resource(Despedida, '/adios')
