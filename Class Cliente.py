class Cliente:
    '''
    Clase que crea objetos de tipo cliente
    '''
    def __init__(self, nombre:str, apellido:str, genero:str, ocupacion:str):
        self._nombre = nombre
        self._apellido = apellido
        self._genero = genero
        self._ocupacion = ocupacion

    #metodo que permite conocer el atributo nombre
    @property
    def nombre(self):
        return self._nombre

    #metodo que permite modificar el valor de nombre
    @nombre.setter
    def nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre

    #metodo que permite conocer el atributo apellido
    @property
    def apellido(self):
        return self._apellido

    #metodo que permite modificar el valor de apellido
    @apellido.setter
    def apellido(self, nuevo_apellido):
        self._apellido = nuevo_apellido

    #metodo que permite conocer el atributo genero
    @property
    def genero(self):
        return self._genero

    #metodo que permite modificar el valor de genero
    @genero.setter
    def genero(self, nuevo_genero):
        self._genero = nuevo_genero

    #metodo que permite conocer el atributo ocupacion
    @property
    def ocupacion(self):
        return self._ocupacion

    #metodo que permite modificar el valor de ocupacion
    @ocupacion.setter
    def ocupacion(self, nueva_ocupacion):
        self._ocupacion = nueva_ocupacion

    def __str__(self):
        return f'Cliente [{self.__dict__.__str__()}]'

if __name__ == '__main__':
    cliente1 = Cliente(nombre="Juan", apellido="Perez"
                       , genero="Masculino", ocupacion="Ingeniero")
    print(cliente1)
