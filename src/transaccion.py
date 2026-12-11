class Transaccion:
    def __init__(self, id_transaccion, monto, pais_origen, pais_destino):
        self.id = id_transaccion
        self.monto = monto
        self.pais_origen = pais_origen
        self.pais_destino = pais_destino

    def __str__(self):
        return f"Transacción {self.id}: ${self.monto} de {self.pais_origen} a {self.pais_destino}"