# Recurso Complementario: Análisis de videos (TikTok)

A continuación, se presenta el análisis de tres videos del canal de TikTok @jhondotdev, contrastando sus enseñanzas con el material de la unidad.

### Video 1: Patrón Strategy y Principio Open/Closed (SOLID)
* **Enlace:** [https://vt.tiktok.com/ZSGYd62Qh/]
* **¿Qué explica?** El video aborda el problema de usar un `switch` gigante para procesar métodos de pago. Cada vez que se agrega uno nuevo, se modifica el mismo archivo, volviéndolo frágil. Propone aplicar el patrón Strategy y el principio Abierto/Cerrado, creando una interfaz común y una clase por cada tipo de pago, de modo que el servicio principal solo use la abstracción.
* **Utilidad que me llevo:** Me sirve para diseñar el sistema de pagos del proyecto de forma desacoplada. Podré añadir nuevos métodos de pago sin alterar el código existente ni arriesgar la lógica ya probada.
* **Matiz / Duda a contrastar:** El video asume que siempre es mejor aplicar Strategy. Verificaré en la bibliografía (como Clean Code o Refactoring) en qué punto exacto un `if/else` simple deja de ser aceptable y se convierte en un problema que obliga a refactorizar.

### Video 2: Patrones de Arquitectura de Software
* **Enlace:** [https://vt.tiktok.com/ZSGYdjJMT/]
* **¿Qué explica?** Distingue entre patrones de diseño (organizan clases) y de arquitectura (organizan el sistema completo). Repasa MVC, Capas, Monolito Modular, Hexagonal, Microservicios, Eventos, CQRS y DDD. Aconseja empezar con un monolito modular bien separado por capas y escalar a microservicios solo cuando el proyecto lo requiera, evitando sobredimensionar desde el inicio.
* **Utilidad que me llevo:** Me da un mapa para justificar la arquitectura de la Parte 3 del proyecto. Priorizaré un diseño ordenado en capas o monolito modular, entendiendo que no existe una arquitectura perfecta, sino la más adecuada para el problema actual.
* **Matiz / Duda a contrastar:** El video sugiere que pasar de monolito a microservicios es un camino natural, pero la bibliografía formal (como los textos de Sam Newman) advierte sobre los altos costos de consistencia de datos y latencia de red. Contrastaré cuándo es realmente necesario dar ese salto.

### Video 3: Diferencia entre Encriptar, Hashear y Base64
* **Enlace:** [https://vt.tiktok.com/ZSGYd3uPB/]
* **¿Qué explica?** Aclara que encriptar es reversible (con llave), hashear es unidireccional (para verificar contraseñas o archivos) y Base64 es solo cambiar el alfabeto (no protege nada). Destaca que para contraseñas no basta con SHA-256 por ser demasiado rápido, sino que se deben usar algoritmos lentos con "sal" como bcrypt, scrypt o Argon2.
* **Utilidad que me llevo:** Es fundamental para el módulo de autenticación del proyecto. Me queda claro que debo aplicar hashing robusto con sal para las contraseñas y que jamás debo usar Base64 o encriptación simétrica para almacenar credenciales de usuarios.
* **Matiz / Duda a contrastar:** El video descarta SHA-256 para contraseñas, lo cual es correcto, pero verificaré en las guías de OWASP los factores de coste (*work factor*) exactos que se recomiendan hoy en día para configurar Argon2 o bcrypt en un entorno real.