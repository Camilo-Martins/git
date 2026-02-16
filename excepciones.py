# excepciones.py

class ClienteError(Exception):
    pass


class EmailInvalidoError(ClienteError):
    pass


class TelefonoInvalidoError(ClienteError):
    pass
