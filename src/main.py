from patrones import TransaccionFactory, DetectorFraudeContext, ReglaMontoEstrategia, ModeloIAEstrategia

if __name__ == "__main__":
    print("--- SISTEMA DE DETECCIÓN DE FRAUDE ---")
    
    tx1 = TransaccionFactory.crear_transaccion("TX-001", 150.0, "Bolivia", "Bolivia")
    tx2 = TransaccionFactory.crear_transaccion("TX-002", 8500.0, "Bolivia", "Rusia")
    
    detector = DetectorFraudeContext(ReglaMontoEstrategia())
    
    print(f"\nEvaluando {tx1}...")
    if detector.ejecutar_deteccion(tx1):
        print("ALERTA: Fraude detectado (Regla Monto).")
    else:
        print("Transacción segura.")

    print(f"\nEvaluando {tx2}...")
    detector.set_estrategia(ModeloIAEstrategia())
    if detector.ejecutar_deteccion(tx2):
        print("ALERTA: Fraude detectado (Modelo IA).")
    else:
        print("Transacción segura.")