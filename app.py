#Desde la libreria flask
#Vamos a importar la clase flask
from sys import api_version

from flask_restful import Api, Resource
from flask import Flask
from rutas import crear_rutas

#vamos a crear un objeto de tipo flask
app = Flask(__name__)

# El parametro que espera recibir es el objeto de flask
#creamos un objeto tipo API y como argumento le pasamos el objeto app
api = Api(app)
# La API sera el programa que se comunique con el dispositivo fisico

#del objeto app ejecutamos el metodo run
crear_rutas(api)

app.run(port=8080, debug=True)
