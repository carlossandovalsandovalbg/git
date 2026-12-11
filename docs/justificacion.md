# Justificación de Patrones de Diseño

| Patrón | Problema del proyecto | Por qué este patrón | Alternativa(s) descartada(s) |
| :--- | :--- | :--- | :--- |
| **Strategy** | El sistema necesita evaluar transacciones con diferentes algoritmos (reglas simples vs. modelos de Machine Learning). | Permite encapsular cada algoritmo en una clase independiente y cambiarlos en tiempo de ejecución sin modificar el contexto principal. | Uso de múltiples `if/else` o un `switch` gigante. Se descartó porque obligaría a modificar el código central al agregar un nuevo modelo. |
| **Factory Method** | La creación del objeto `Transaccion` requiere validaciones previas y podría volverse compleja. | Centraliza la lógica de creación en un solo lugar, desacoplando la clase `main` de la implementación concreta del objeto. | Instanciación directa (`Transaccion(...)`). Se descartó porque acopla fuertemente el código cliente a la clase concreta. |