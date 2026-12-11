# Glosario de Diseño de Software

## Principios
*   **Cohesión:** Es el grado en que las responsabilidades de una clase o módulo están relacionadas entre sí. Una alta cohesión significa que la clase hace una sola cosa bien.
*   **Acoplamiento:** Es el nivel de dependencia entre dos módulos. Buscamos un bajo acoplamiento para que un cambio en un módulo no obligue a cambiar otros.
*   **Responsabilidad única (SRP):** Una clase debe tener una, y solo una, razón para cambiar. Es decir, debe encargarse de una única tarea o funcionalidad.
*   **Abierto/cerrado (OCP):** Las entidades de software deben estar abiertas para su extensión, pero cerradas para su modificación. Se pueden agregar nuevas funciones sin tocar el código viejo.
*   **Liskov (LSP):** Los objetos de una clase derivada (hija) deben poder sustituir a los objetos de la clase base (padre) sin alterar el correcto funcionamiento del programa.
*   **Segregación de interfaces (ISP):** Es mejor tener muchas interfaces específicas que una sola interfaz general. Ninguna clase debe verse obligada a implementar métodos que no utiliza.
*   **Inversión de dependencias (DIP):** Los módulos de alto nivel no deben depender de los de bajo nivel; ambos deben depender de abstracciones (interfaces), no de implementaciones concretas.

## Patrones de Diseño
*   **Strategy (Estrategia):** Permite definir una familia de algoritmos, encapsularlos y hacerlos intercambiables en tiempo de ejecución.
*   **Observer (Observador):** Define una dependencia de uno a muchos, para que cuando un objeto cambie de estado, notifique automáticamente a sus dependientes.
*   **Factory Method (Fábrica):** Define una interfaz para crear un objeto, pero deja que las subclases decidan qué clase instanciar.
*   **Adapter (Adaptador):** Permite que dos interfaces incompatibles trabajen juntas, convirtiendo la interfaz de una clase en otra que el cliente espera.
*   **Decorator (Decorador):** Añade responsabilidades a un objeto de forma dinámica y flexible, sin necesidad de crear una subclase.
*   **Repository (Repositorio):** Actúa como intermediario entre la lógica de negocio y la base de datos, ocultando los detalles de la persistencia.

## Hábitos de Código Limpio
*   **Nombres que revelan la intención:** Las variables, funciones y clases deben llamarse de forma que expliquen qué hacen o qué representan, sin necesidad de comentarios.
*   **Funciones pequeñas:** Las funciones deben hacer una sola cosa y hacerla bien. Deben ser cortas.
*   **Manejo claro de errores:** Usar excepciones en lugar de códigos de error, y proporcionar mensajes que expliquen qué falló.
*   **Comentarios que explican el porqué:** Los comentarios deben explicar la razón de una decisión técnica, no qué hace el código (el código ya lo dice).
*   **Convenciones de nomenclatura:**
    *   *camelCase:* Para variables y funciones (ej. `miVariable`, `calcularTotal`).
    *   *PascalCase:* Para clases (ej. `MiClase`).
    *   *snake_case:* Para variables y funciones en Python (ej. `mi_variable`, `calcular_total`).
    *   *UPPER_SNAKE_CASE:* Para constantes (ej. `PI_VALOR`).
    *   *kebab-case:* Para nombres de archivos o URLs (ej. `mi-archivo.html`).

## Programación Orientada a Objetos (POO)
*   **POO:** Paradigma de programación que se basa en organizar el software en torno a "objetos" (datos y comportamientos) en lugar de funciones y lógica.
*   **Clase:** Es el molde o plantilla a partir del cual se crean los objetos. Define atributos y métodos.
*   **Atributo:** Son las características o propiedades que tiene una clase (ej. color, tamaño).
*   **Método:** Son las acciones o comportamientos que puede realizar un objeto (ej. caminar, calcular).
*   **Constructor:** Es un método especial que se ejecuta automáticamente al crear un objeto para inicializar sus atributos.
*   **Destructor:** Método que se ejecuta cuando un objeto se destruye para liberar recursos.
*   **Objeto (Instancia):** Es un ejemplar concreto creado a partir de una clase (el molde).
*   **Abstracción:** Es enfocarse en los aspectos esenciales de un objeto e ignorar los detalles irrelevantes.
*   **Encapsulamiento:** Consiste en proteger los datos internos de un objeto, permitiendo su acceso solo a través de métodos públicos.
*   **Herencia:** Permite crear nuevas clases basadas en clases existentes, heredando sus atributos y métodos.
*   **Polimorfismo:** Capacidad de que un mismo método o mensaje pueda comportarse de diferentes formas dependiendo del objeto que lo reciba.

## Aplicación en mi Proyecto (Detección de Fraude)
*   **Patrón Repository:** Lo usaré para abstraer el acceso a la base de datos de transacciones bancarias. Así, si mañana cambiamos de MySQL a PostgreSQL, la lógica de detección de fraude no se verá afectada.
*   **Patrón Strategy:** Lo aplicaré para encapsular diferentes algoritmos de detección (por ejemplo, uno basado en reglas, otro basado en Machine Learning). El sistema podrá cambiar de estrategia según el tipo de transacción.
*   **Encapsulamiento:** La clase `Transaccion` tendrá sus datos (monto, origen) protegidos. Solo se podrá modificar su estado a través de métodos validados, evitando alteraciones externas indebidas.