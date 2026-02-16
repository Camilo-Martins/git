# gestor_clientes.py
from logger_config import logger


class GestorClientes:

    def __init__(self):
        self._clientes = {}

    def agregar_cliente(self, cliente):
        if cliente.id in self._clientes:
            raise ValueError("Cliente ya existe")
        self._clientes[cliente.id] = cliente
        logger.info(f"Cliente agregado: {cliente}")

    def eliminar_cliente(self, id_cliente):
        if id_cliente not in self._clientes:
            raise ValueError("Cliente no encontrado")
        del self._clientes[id_cliente]
        logger.info(f"Cliente eliminado: {id_cliente}")

    def obtener_cliente(self, id_cliente):
        return self._clientes.get(id_cliente)

    def listar_clientes(self):
        return list(self._clientes.values())
