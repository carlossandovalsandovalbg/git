# Archivo de prueba: Simulación de detección de fraude
# Proyecto: Detección de fraude en entidades financieras mediante IA

def evaluar_transaccion(monto, pais_origen, pais_destino):
    print(f"Analizando transacción por un monto de: ${monto}")
    
    # Simulación de regla simple (en el proyecto real se usará un modelo de IA)
    if monto > 5000 and pais_origen != pais_destino:
        return "ALERTA: Posible fraude detectado. Transacción bloqueada."
    else:
        return "Transacción aprobada."

# Prueba del sistema
if __name__ == "__main__":
    print("--- SISTEMA DE DETECCIÓN DE FRAUDE ---")
    print(evaluar_transaccion(150, "Bolivia", "Bolivia"))
    print(evaluar_transaccion(8000, "Bolivia", "Rusia"))