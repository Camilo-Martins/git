# cliente.py
from abc import ABC, abstractmethod
import re
from excepciones import EmailInvalidoError, TelefonoInvalidoError


class Cliente(ABC):

    def __init__(self, id, nombre, email, telefono, direccion):
        self._id = id
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self.direccion = direccion

    @property
    def id(self):
        return self._id

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if not re.match(r"[^@]+@[^@]+\.[^@]+", valor):
            raise EmailInvalidoError("Formato de email inválido")
        self._email = valor

    @property
    def telefono(self):
        return self._telefono

    @telefono.setter
    def telefono(self, valor):
        if not valor.isdigit():
            raise TelefonoInvalidoError("Teléfono debe contener solo números")
        self._telefono = valor

    @abstractmethod
    def calcular_descuento(self):
        pass

    def __str__(self):
        return f"{self.nombre} ({self.email})"

    def __eq__(self, other):
        return isinstance(other, Cliente) and self.id == other.id

class ClienteRegular(Cliente):

    def calcular_descuento(self):
        return 0.05


class ClientePremium(Cliente):

    def calcular_descuento(self):
        return 0.15


class ClienteCorporativo(Cliente):

    def __init__(self, id, nombre, email, telefono, direccion, empresa):
        self.empresa = empresa
        super().__init__(id, nombre, email, telefono, direccion)

    def calcular_descuento(self):
        return 0.25
    

