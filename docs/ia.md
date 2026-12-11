# Registro de Uso de Inteligencia Artificial

Para el desarrollo de este componente, se utilizó la herramienta de IA **DeepSeek** como asistente de programación.

*   **¿Qué le pedí?**
    1.  Ideas para implementar los patrones Strategy y Factory Method en un sistema de fraude.
    2.  El código base en Python para las clases (Transaccion, Estrategias, Factory).
    3.  El código fuente para los Diagramas de Clases y de Secuencia en PlantUML.

*   **¿Qué corregí de su resultado?**
    1.  Ajusté la clase `ReglaMontoEstrategia` para que solo alertara si el país de origen era distinto al de destino.
    2.  En el Diagrama de Secuencia, invertí el bloque de decisión (`alt`) para que el flujo "Es Fraude" bloqueara la transacción lógicamente.
    3.  Eliminé un método innecesario en `Transaccion` que violaba el principio KISS.