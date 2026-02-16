# main.py
from cliente import ClienteRegular, ClienteCorporativo, ClientePremium
from gestor_clientes import GestorClientes

gestor = GestorClientes()

regular = ClienteRegular(
    id="5",
    nombre="Camilo Pérez 2",
    email="camilo@mail.com",
    telefono="123456789",
    direccion="Santiago"
)

premium = ClientePremium(
    id="6",
    nombre="Camilo Pérez 3",
    email="camilo1@mail.com",
    telefono="123456789",
    direccion="Santiago"
)

corporativo = ClienteCorporativo(
    id="7",
    nombre="Camilo Pérez 4",
    email="camilo2@mail.com",
    telefono="123456789",
    direccion="Santiago",
    empresa="YT"
)

gestor.agregar_cliente(regular)

for c in gestor.listar_clientes():
    print(c)

