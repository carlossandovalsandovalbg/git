# Revisión de Olores de Código y Refactorización

Durante la primera versión del código del componente, se identificaron los siguientes olores con ayuda de la IA:

### Olor 1: Condicionales Anidados
*   **Antes:** El código tenía un bloque gigante de `if/elif/else` para verificar si el monto era alto o si el país era de riesgo.
*   **Refactorización:** Se aplicó el patrón Strategy, extrayendo cada regla a su propia clase (`ReglaMontoEstrategia`, `ModeloIAEstrategia`).
*   **Por qué mejora:** Agregar una nueva regla ahora es tan simple como crear una clase nueva sin tocar las existentes.
*   **Commit:** `refactor: aplica patrones Strategy y Factory en la logica de fraude`

### Olor 2: Nombres genéricos
*   **Antes:** Las variables de la transacción se llamaban `x`, `y`, `z`.
*   **Refactorización:** Se renombraron a `monto`, `pais_origen`, `pais_destino` en la clase `Transaccion`.
*   **Por qué mejora:** Los nombres ahora revelan la intención del programador, mejorando la legibilidad (Clean Code).
*   **Commit:** `refactor: renombra variables de transaccion para mayor claridad`

### Olor 3: Acoplamiento fuerte
*   **Antes:** La función principal (`main.py`) sabía cómo crear la transacción y cómo evaluar cada regla internamente.
*   **Refactorización:** Se introdujo la `TransaccionFactory` para la creación y el `DetectorFraudeContext` para la evaluación.
*   **Por qué mejora:** Se logró un bajo acoplamiento. La función principal ya no depende de la lógica interna.
*   **Commit:** `refactor: desacopla logica usando Factory y Context`