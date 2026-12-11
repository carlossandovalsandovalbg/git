from transaccion import Transaccion

# --- Patrón Strategy ---
class IEstrategiaFraude:
    def evaluar_transaccion(self, transaccion):
        pass

class ReglaMontoEstrategia(IEstrategiaFraude):
    def evaluar_transaccion(self, transaccion):
        if transaccion.monto > 5000 and transaccion.pais_origen != transaccion.pais_destino:
            return True
        return False

class ModeloIAEstrategia(IEstrategiaFraude):
    def evaluar_transaccion(self, transaccion):
        paises_riesgo = ["Corea del Norte", "Rusia", "Irán"]
        if transaccion.pais_destino in paises_riesgo:
            return True
        return False

class DetectorFraudeContext:
    def __init__(self, estrategia):
        self._estrategia = estrategia

    def set_estrategia(self, estrategia):
        self._estrategia = estrategia

    def ejecutar_deteccion(self, transaccion):
        return self._estrategia.evaluar_transaccion(transaccion)

# --- Patrón Factory ---
class TransaccionFactory:
    @staticmethod
    def crear_transaccion(id_tx, monto, origen, destino):
        return Transaccion(id_tx, monto, origen, destino)