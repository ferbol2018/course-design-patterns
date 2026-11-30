# Informe de refactorización de software
## Aplicación REST de gestión de productos, categorías y favoritos

**Asignatura:** Patrones de Diseño de Software  
**Docente:** Edwin Alexander Puertas Del Castillo  
**Proyecto:** Actividad evaluativa 2 - Hacia un código más legible y mantenible en el tiempo 
**Lenguaje:** Python  
**Framework:** Flask y Flask-RESTful  
**Estado del documento:** En elaboración  
**Fecha de inicio:** 29 de noviembre de 2026
**Presentado por:** Fernando José Bolivar Navarro

---

# 1. Introducción

El presente documento registra el proceso de análisis, diagnóstico y refactorización de una aplicación REST desarrollada en Python mediante Flask y Flask-RESTful.

El proyecto inicial permite realizar operaciones relacionadas con autenticación, consulta y creación de productos, administración de categorías y gestión de favoritos.

A partir de la inspección del código fuente y de pruebas funcionales realizadas mediante Postman, se identificaron defectos funcionales, problemas de persistencia, duplicación de lógica y oportunidades de mejora en la organización de responsabilidades.

El propósito de la refactorización es mejorar la calidad interna del software, facilitar su mantenimiento, reducir el acoplamiento y aplicar patrones de diseño que respondan a problemas reales de la implementación original.

# 2. Objetivos

## 2.1. Objetivo general

Refactorizar una API REST desarrollada en Python, aplicando principios SOLID, buenas prácticas de programación y patrones de diseño para mejorar su estructura, mantenibilidad, confiabilidad y calidad funcional.

## 2.2. Objetivos específicos

- Identificar y documentar los defectos funcionales y problemas de diseño de la aplicación original.
- Reproducir los comportamientos problemáticos mediante pruebas funcionales.
- Analizar las responsabilidades de los componentes y sus dependencias.
- Diseñar una arquitectura que facilite la separación de responsabilidades.
- Aplicar patrones de diseño justificados por las necesidades del proyecto.
- Verificar que las funcionalidades originales continúen operando correctamente después de la refactorización.
- Comparar el estado inicial y final de la aplicación.

# 3. Descripción del sistema original

La aplicación consiste en una API REST que utiliza Flask y Flask-RESTful para exponer recursos HTTP.

Las funcionalidades identificadas son:

- Autenticación de usuarios.
- Consulta y filtrado de productos.
- Consulta y administración de categorías.
- Registro y eliminación de productos favoritos.
- Persistencia de información mediante archivos JSON.

## 3.1. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python | Lenguaje de programación |
| Flask | Framework web |
| Flask-RESTful | Implementación de recursos REST |
| JSON | Almacenamiento de datos |
| Postman | Pruebas funcionales |
| PowerShell | Administración y ejecución del proyecto |
| Git | Control de versiones y almacenamiento remoto del código, mediante las ramas main y refactorizacion. |

## 3.2. Estructura original identificada

- `app.py`: inicialización de la aplicación y registro de rutas.
- `endpoints/`: recursos HTTP de autenticación, productos, categorías y favoritos.
- `utils/database_connection.py`: acceso y persistencia de información JSON.
- `db.json`: almacenamiento de productos, categorías y favoritos.
- `db_bck.json`: archivo de respaldo de los datos.

# 4. Diagnóstico inicial

El diagnóstico se realizó mediante dos actividades complementarias:

1. Inspección estática del código fuente.
2. Pruebas funcionales de los endpoints mediante Postman.

Los hallazgos se clasifican según su naturaleza y el tipo de evidencia disponible.

## 4.1. Hallazgos identificados

| ID | Hallazgo | Clasificación | Estado |
|---|---|---|---|
| CS-01 | Inconsistencia entre el token generado y el token validado | Defecto funcional y duplicación | Confirmado |
| CS-02 | Doble inserción de productos y categorías por referencias compartidas | Defecto de persistencia | Confirmado |
| CS-03 | Validación incorrecta de categorías duplicadas | Defecto lógico | Confirmado en código |
| CS-04 | Generación de identificadores mediante longitud de listas | Problema de diseño | Confirmado en código |
| CS-05 | Error en el filtrado durante la eliminación de categorías | Defecto lógico | Confirmado en código |
| CS-06 | Configuración de favoritos con un archivo JSON inexistente | Defecto de configuración y persistencia | Confirmado |
| CS-07 | Invocación de un método `save_favorites()` inexistente | Defecto de implementación | Confirmado |
| CS-08 | Ausencia de validación de autenticación en la creación de productos | Defecto de seguridad | Confirmado en código |
| CS-09 | Concentración de responsabilidades en recursos y persistencia | Problema arquitectónico | Identificado |
| CS-10 | Respuesta HTTP exitosa sin persistencia efectiva de favoritos | Defecto funcional | Reproducido |
| CS-11 | Error HTTP 500 al intentar eliminar favoritos | Defecto funcional | Reproducido |

## 4.2. Evidencias de autenticación

Las pruebas realizadas demostraron que el endpoint de autenticación entrega el token `abcd12345`, mientras que los recursos protegidos aceptan `abcd1234`.

Esto produce un comportamiento inconsistente: las credenciales correctas permiten obtener un token, pero dicho token no permite acceder a los recursos protegidos.

La situación fue reproducida mediante solicitudes a los endpoints de productos, categorías y favoritos.

**Evidencias relacionadas:** EV-01, EV-02, EV-03, EV-04, EV-05, EV-06 y EV-07.

## 4.3. Evidencias de productos y categorías

Las pruebas de consulta, filtrado y creación permitieron comprobar el funcionamiento básico de los recursos.

También se identificó un problema de inserción duplicada relacionado con la modificación de listas compartidas entre los recursos y la clase encargada de persistir los datos.

La creación de categorías mostró que una misma categoría podía almacenarse dos veces.

**Evidencias relacionadas:** EV-08, EV-09, EV-10 y EV-11.

## 4.4. Evidencias de favoritos

Se realizaron pruebas de creación y eliminación de favoritos.

La solicitud POST devolvió HTTP 201 Created, pero el registro no fue almacenado porque el recurso utilizaba un archivo `favorites.json` inexistente.

La solicitud DELETE devolvió HTTP 500 Internal Server Error debido a la invocación de un método `save_favorites()` que no está implementado en la clase `DatabaseConnection`.

Estos resultados demuestran inconsistencias entre las respuestas HTTP y las operaciones reales de persistencia.

**Evidencias relacionadas:** EV-13 (creación de favorito), EV-14 (consulta de lista de favoritos vacía) y EV-15 (error durante la eliminación de favoritos).

# 5. Análisis y propuesta de solución

Los problemas identificados muestran la necesidad de reorganizar la arquitectura para evitar que los recursos HTTP concentren responsabilidades relacionadas con autenticación, validación, reglas de negocio y persistencia.

La propuesta inicial contempla:

- Centralizar la autenticación.
- Separar el acceso a datos de la lógica de negocio.
- Implementar validaciones consistentes.
- Unificar la persistencia de productos, categorías y favoritos.
- Mejorar el manejo de errores.
- Separar la configuración de la aplicación del registro de rutas.

# 6. Patrones de diseño seleccionados

A partir del diagnóstico y de los problemas identificados, se seleccionaron tres patrones de diseño que permiten mejorar la organización, mantenibilidad y separación de responsabilidades de la aplicación.

### 6.1. Repository

Se implementó para separar el acceso y la persistencia de los datos de los recursos HTTP y de la lógica de negocio.

Su aplicación se refleja en:

- `JsonRepository`: centraliza la lectura y escritura de archivos JSON.
- `ProductRepository`: administra las operaciones de persistencia de productos.
- `CategoryRepository`: administra las operaciones de persistencia de categorías.
- `FavoriteRepository`: administra las operaciones de persistencia de favoritos.

### 6.2. Decorator

Se implementó mediante el decorador `@require_token`, encargado de validar el token de autenticación antes de ejecutar los métodos protegidos de los recursos.

Se integró en las operaciones GET, POST y DELETE de los recursos de productos, categorías y favoritos, evitando repetir la lógica de autenticación en cada método.

### 6.3. Service Layer

Se implementó para separar las reglas de negocio de la atención de solicitudes HTTP y del acceso a datos.

Se crearon los siguientes servicios:

- `ProductService`: gestiona las operaciones y reglas de negocio relacionadas con productos.
- `CategoryService`: gestiona la creación, consulta y eliminación de categorías, incluyendo la validación de duplicados.
- `FavoriteService`: gestiona la creación, consulta y eliminación de favoritos, incluyendo la prevención de registros duplicados.

### 6.4. Patrón evaluado y no implementado

También se consideró el patrón Application Factory para organizar la creación y configuración de la aplicación Flask. Sin embargo, se decidió no implementarlo porque, dentro del alcance de este proyecto, no se identificó una necesidad concreta que justificara agregar esa abstracción.

La creación de la aplicación y el registro de sus rutas permanecen centralizados en `app.py`, manteniendo la solución enfocada en los problemas que se identificaron durante el diagnóstico.

# 7. Implementación de la refactorización

## 7.1. Implementación inicial del patrón Repository

### Problema abordado

La clase original `DatabaseConnection`, ubicada en `utils/database_connection.py`, concentraba operaciones de lectura y escritura de archivos JSON, además de métodos específicos para gestionar productos, categorías y favoritos.

Esta estructura generaba acoplamiento entre la persistencia de datos y las funcionalidades de la aplicación, dificultando la separación de responsabilidades y la reutilización del código.

### Solución implementada

Se creó el archivo `repositories/json_repository.py`, que contiene la clase `JsonRepository`, encargada de centralizar las operaciones de lectura y escritura de archivos JSON.

La clase incorpora los siguientes métodos:

- `read()`: permite recuperar los datos almacenados en un archivo JSON.
- `write(data)`: permite persistir información en formato JSON.

La implementación utiliza `pathlib.Path` para gestionar las rutas de los archivos y el módulo `json` para la serialización y deserialización de los datos.

### Validación funcional

Se realizó una prueba utilizando un archivo JSON temporal, con el propósito de verificar el funcionamiento de las operaciones de escritura y lectura.

Durante la prueba se almacenó un conjunto de datos de ejemplo y posteriormente se recuperó mediante el método `read()`. El resultado permitió comprobar que los datos se almacenaron y recuperaron correctamente, conservando su estructura y valores.

**Resultado:** prueba funcional de lectura y escritura satisfactoria.

**Evidencia:** EV-16 – Prueba funcional del repositorio JSON.

### Estado de la implementación

Se cuenta con un repositorio genérico de persistencia JSON funcional, que constituye la base para la creación de repositorios específicos y la posterior integración con la capa de servicios.

Posteriormente, este repositorio genérico fue reutilizado en los módulos de productos, categorías y favoritos, mediante la implementación de repositorios específicos. De esta manera, se centralizó el acceso a los datos y se redujo el acoplamiento entre los recursos HTTP y la persistencia.

### 7.2. Implementación del repositorio de productos

Se creó la clase `ProductRepository` en el archivo `repositories/product_repository.py`, aplicando el patrón Repository para separar el acceso a los datos de la lógica de los endpoints.

La clase utiliza internamente `JsonRepository` y proporciona las siguientes operaciones:

- `get_all()`: consulta todos los productos.
- `get_by_id(product_id)`: busca un producto por su identificador.
- `get_by_category(category)`: filtra productos por categoría.
- `add(new_product)`: agrega un producto y persiste los cambios.

**Validación realizada:**

Se ejecutaron pruebas de lectura, búsqueda por identificador y filtrado por categoría sobre el archivo `db.json`.

Resultados:
- Total de productos consultados: 22.
- Producto encontrado con ID 1: T-Shirt.
- Productos encontrados en la categoría `men`: 8.

Las pruebas fueron satisfactorias y no requirieron modificar la estructura de la base de datos original.

**Evidencia:** EV-17-prueba-product-repository.png.

**Estado:** Repositorio de productos creado y pruebas iniciales de consulta aprobadas. La integración con ProductsResource fue implementada y validada mediante pruebas funcionales en Postman, como se describe en el apartado 7.4.

### 7.3. Validación de escritura del repositorio de productos

Se realizó una prueba de escritura utilizando un archivo JSON temporal (`test_products.json`), con el propósito de verificar que `ProductRepository` pudiera agregar y recuperar productos sin alterar la base de datos original.

**Pruebas realizadas:**
- Inicialización de un archivo JSON con una colección de productos vacía.
- Inserción de un producto de prueba.
- Recuperación de la colección mediante `get_all()`.
- Búsqueda del producto insertado mediante `get_by_id()`.

**Resultado:** Las operaciones finalizaron correctamente. El producto fue persistido y recuperado con sus atributos originales.

**Evidencia:** EV-18-prueba-escritura-product-repository.png.

**Estado:** Pruebas iniciales de lectura, filtrado y escritura del repositorio de productos aprobadas. Integración con `ProductsResource` realizada y validada mediante pruebas en Postman.

### 7.4. Integración del ProductRepository con ProductsResource

Se realizó la integración del patrón Repository con el endpoint `ProductsResource`, sustituyendo el acceso directo a la base de datos JSON por la utilización de la clase `ProductRepository`.

Con esta modificación, la responsabilidad de consultar, filtrar y almacenar productos queda delegada al repositorio, mientras que el endpoint se encarga de recibir las solicitudes HTTP, validar el token en las consultas y devolver las respuestas correspondientes.

**Operaciones integradas y pruebas realizadas:**

- Consulta de todos los productos mediante `GET /products`.
- Filtrado de productos por categoría mediante `GET /products?category=men`.
- Consulta de un producto específico mediante `GET /products/1`.
- Verificación de la respuesta 404 al consultar un producto inexistente mediante `GET /products/999`.
- Creación de un producto mediante `POST /products`.
- Recuperación del producto creado mediante `GET /products/22`, comprobando que la información quedó persistida en el archivo `db.json`.

**Resultados:** Las pruebas realizadas en Postman finalizaron correctamente. El endpoint pudo consultar, filtrar y recuperar productos mediante `ProductRepository`. También se comprobó la creación de un producto y su posterior recuperación desde el almacenamiento JSON.

**Evidencias:** EV-19 a EV-24, correspondientes a las pruebas de integración del repositorio con el endpoint de productos.

**Estado:** Integración del patrón Repository en el módulo de productos implementada y validada.

**Evolución de la implementación:** Esta integración representó una etapa intermedia de la refactorización. Posteriormente, con la implementación del patrón Service Layer, documentada en la sección 7.6, la comunicación entre `ProductsResource` y `ProductRepository` quedó mediada por `ProductService`, logrando una separación más clara entre la capa HTTP, la lógica de negocio y la persistencia.

### 7.5. Implementación del patrón Decorator para la autenticación

**Problema abordado**

En la implementación original, la validación del token de autenticación se encontraba repetida directamente en los métodos de los recursos HTTP. Esto generaba duplicación de código y dificultaba el mantenimiento de las reglas de seguridad.

Adicionalmente, se identificó que el método `POST` de `ProductsResource` no realizaba validación del token, permitiendo solicitudes de creación de productos sin autenticación.

También existía una inconsistencia entre el token generado por el endpoint `/auth` (`abcd12345`) y el token aceptado por los recursos protegidos (`abcd1234`).

**Solución implementada**

Se creó el archivo `security/auth_decorator.py`, donde se implementó el decorador `require_token`.

Este componente utiliza `functools.wraps` para conservar los metadatos del método decorado y `flask.request` para obtener el encabezado `Authorization` de cada solicitud.

El decorador realiza las siguientes operaciones:

- Obtiene el token enviado en el encabezado `Authorization`.
- Comprueba que el token esté presente.
- Valida que el token corresponda al valor autorizado.
- Devuelve una respuesta HTTP 401 cuando el token no existe o es inválido.
- Permite ejecutar el método original cuando la autenticación es correcta.

**Integración con ProductsResource**

Se incorporó el decorador `@require_token` en los métodos `get()` y `post()` de `ProductsResource`.

Con esta modificación, la autenticación quedó separada de la lógica de consulta y creación de productos. Los métodos del recurso ya no necesitan implementar directamente las comprobaciones del token.

Esta solución también corrigió la ausencia de validación de autenticación que existía en el método `POST`.

**Corrección de la inconsistencia del token**

Durante las pruebas se comprobó que el endpoint `/auth` generaba un token diferente al aceptado por los recursos protegidos.

Para corregir esta inconsistencia, se unificó el valor del token generado en `endpoints/auth.py` con el valor validado por el decorador: `abcd1234`.

De esta manera, el token obtenido durante el inicio de sesión puede utilizarse para acceder a los recursos protegidos.

**Pruebas funcionales realizadas**

Se ejecutaron pruebas mediante Postman para verificar el comportamiento del decorador:

| Prueba | Resultado esperado | Resultado obtenido |
|---|---|---|
| GET /products con token válido | 200 OK | 200 OK |
| GET /products sin token | 401 Unauthorized | 401 Unauthorized |
| GET /products con token inválido | 401 Unauthorized | 401 Unauthorized |
| POST /products sin token | 401 Unauthorized | 401 Unauthorized |
| POST /auth con credenciales válidas | 200 OK | 200 OK |
| GET /products utilizando el token generado por /auth | 200 OK | 200 OK |

Las seis pruebas finalizaron satisfactoriamente.

**Evidencias**

- EV-25: GET de productos con token válido.
- EV-26: GET de productos sin token.
- EV-27: GET de productos con token inválido.
- EV-28: POST de productos sin token.
- EV-29: Inicio de sesión con token unificado.
- EV-30: Acceso a productos utilizando el token generado por el inicio de sesión.

**Estado de implementación**

El patrón Decorator fue implementado e integrado en el recurso de productos. Las pruebas funcionales confirmaron la centralización de la autenticación, el rechazo de solicitudes no autorizadas y la compatibilidad entre el proceso de inicio de sesión y el acceso a los productos.

Posteriormente, el decorador `@require_token` también se integró en los métodos GET, POST y DELETE de `CategoriesResource` y `FavoritesResource`. De esta manera, los módulos de productos, categorías y favoritos comparten un mecanismo centralizado de autenticación. Las pruebas funcionales de las tres rutas confirmaron el rechazo de solicitudes sin token y el acceso con un token válido.

### 7.6. Implementación del patrón Service Layer

**Problema abordado**

Después de integrar `ProductRepository`, se identificó que el recurso `ProductsResource` todavía concentraba responsabilidades relacionadas con la lógica de negocio, como la generación de identificadores, la construcción de nuevos productos y la coordinación de las operaciones de consulta y creación.

Aunque el patrón Repository permitió separar el acceso a los datos, todavía era necesario establecer una capa intermedia que aislara las reglas de negocio de los recursos HTTP.

**Solución implementada**

Se creó el directorio `services/` y el archivo `services/product_service.py`, donde se implementó la clase `ProductService`.

Esta clase utiliza `ProductRepository` para acceder a los datos y centraliza las operaciones relacionadas con la gestión de productos.

Se implementaron los siguientes métodos:

- `get_all_products()`: obtiene todos los productos mediante el repositorio.
- `get_product_by_id(product_id)`: consulta un producto por su identificador.
- `get_products_by_category(category)`: obtiene los productos correspondientes a una categoría.
- `create_product(name, category, price)`: construye un nuevo producto, calcula el siguiente identificador disponible y delega su almacenamiento al repositorio.

Adicionalmente, el constructor permite recibir una instancia de repositorio mediante inyección de dependencias, facilitando las pruebas y reduciendo el acoplamiento entre componentes.

**Integración con ProductsResource**

Se modificó `endpoints/products.py` para utilizar `ProductService` en lugar de acceder directamente a `ProductRepository`.

Con esta modificación, el recurso HTTP conserva las responsabilidades relacionadas con la recepción de solicitudes, lectura de parámetros, autenticación y generación de respuestas HTTP.

La lógica de negocio relacionada con la consulta, filtrado y creación de productos queda delegada a la capa de servicios.

Se conservaron las rutas, los parámetros, la estructura de las respuestas y los códigos de estado HTTP existentes.

El flujo de responsabilidades quedó organizado de la siguiente manera:

1. `ProductsResource`: recibe y procesa la solicitud HTTP.
2. `ProductService`: ejecuta la lógica de negocio.
3. `ProductRepository`: gestiona las operaciones sobre los productos.
4. `JsonRepository`: realiza la lectura y escritura del archivo JSON.

**Pruebas funcionales realizadas**

Se ejecutaron pruebas mediante Postman para verificar la integración de la capa de servicios:

| Prueba | Resultado esperado | Resultado obtenido |
|---|---|---|
| GET /products | 200 OK | 200 OK |
| GET /products?category=men | 200 OK | 200 OK |
| GET /products/1 | 200 OK | 200 OK |
| GET /products/999 | 404 Not Found | 404 Not Found |
| POST /products | 201 Created | 201 Created |
| GET /products/22, después de la creación | 200 OK | 200 OK |

Las pruebas confirmaron que las operaciones de consulta, filtrado y creación continuaron funcionando después de introducir la nueva capa de servicios.

También se verificó que el producto creado mediante POST pudiera recuperarse posteriormente, comprobando su persistencia en el archivo `db.json`.

**Control de los datos de prueba**

Después de comprobar la persistencia, se restauró el archivo `db.json` al estado registrado en el repositorio Git, evitando conservar el producto utilizado durante la prueba.

La verificación posterior confirmó que la base de datos volvió a contener sus 22 productos originales.

**Evidencias**

- EV-31: Consulta de todos los productos mediante Service Layer.
- EV-32: Filtrado de productos por categoría mediante Service Layer.
- EV-33: Consulta de producto por identificador mediante Service Layer.
- EV-34: Respuesta 404 al consultar un producto inexistente.
- EV-35: Creación de producto mediante Service Layer.
- EV-36: Verificación de persistencia del producto creado.

**Estado de implementación**

El patrón Service Layer fue implementado e integrado en el módulo de productos. Las pruebas funcionales realizadas en Postman confirmaron la correcta delegación de las operaciones de negocio y la conservación del comportamiento esperado de la API.

La arquitectura Service Layer fue extendida posteriormente a los módulos de categorías y favoritos, como se documenta en los apartados 7.7 y 7.8.

### 7.7. Refactorización del módulo de categorías: Category Repository y Category Service

#### Problemas identificados

En la implementación original de `CategoriesResource` se identificaron los siguientes problemas:

- El recurso accedía directamente a `DatabaseConnection`, generando acoplamiento entre la capa de presentación y la persistencia.
- La validación de categorías duplicadas comparaba una cadena de texto con una lista de diccionarios, por lo que no funcionaba correctamente.
- La creación de categorías podía producir registros duplicados debido a la modificación de una lista compartida y a una segunda inserción en la base de datos.
- La generación de identificadores mediante el tamaño de la lista podía ocasionar colisiones después de eliminar registros.
- El método DELETE presentaba errores en el orden de configuración del parser y en la comparación de categorías.
- La lógica de negocio y el acceso a los datos estaban concentrados en el recurso.

#### Solución implementada

Se aplicaron los patrones Repository y Service Layer, reutilizando `JsonRepository`, implementado anteriormente.

**1. CategoryRepository**

Se creó `repositories/category_repository.py`, encargado de centralizar las operaciones de persistencia de categorías:

- `get_all()`: obtiene todas las categorías.
- `get_by_id()`: consulta una categoría por su identificador.
- `add()`: agrega una categoría y persiste los cambios.
- `remove()`: elimina una categoría por su nombre.

El repositorio utiliza `JsonRepository` para leer y escribir la información en `db.json`.

**2. CategoryService**

Se creó `services/category_service.py` para concentrar las reglas de negocio:

- Consulta de todas las categorías y de una categoría por ID.
- Validación de duplicados sin distinguir entre mayúsculas y minúsculas.
- Generación de identificadores a partir del máximo ID existente.
- Creación y eliminación de categorías mediante el repositorio.

**3. Integración con CategoriesResource**

Se modificó `endpoints/categories.py` para delegar las operaciones en `CategoryService`.

También se aplicó el decorador `@require_token` a los métodos GET, POST y DELETE, reutilizando el patrón Decorator implementado anteriormente.

Se conservaron las rutas y los métodos HTTP existentes.

#### Pruebas funcionales realizadas en Postman

| Prueba | Resultado esperado | Resultado obtenido |
|---|---|---|
| Consultar todas las categorías | 200 OK | Correcto |
| Consultar categoría por ID | 200 OK | Correcto |
| Consultar categoría inexistente | 404 Not Found | Correcto |
| Crear una categoría | 201 Created | Correcto |
| Intentar crear una categoría duplicada (`MEN`) | 400 Bad Request | Correcto |
| Eliminar una categoría | 200 OK | Correcto |
| Verificar la eliminación | 200 OK | Correcto |
| Consultar categorías sin token | 401 Unauthorized | Correcto |

#### Evidencias

Las pruebas y sus resultados se documentaron mediante las siguientes capturas:

- EV-37: consulta de todas las categorías.
- EV-38: consulta de categoría por ID.
- EV-39: consulta de categoría inexistente.
- EV-40: creación de categoría.
- EV-41: validación de categoría duplicada.
- EV-42: eliminación de categoría.
- EV-43: verificación de eliminación.
- EV-44: protección del endpoint sin token.

Todas las capturas se encuentran en `docs/evidencias/03_refactorizacion/`.

#### Resultado de la refactorización

La separación de responsabilidades permitió reducir el acoplamiento del recurso con la persistencia, centralizar las reglas de negocio y corregir los errores de creación, validación y eliminación de categorías.

Al finalizar las pruebas se restauró el archivo `db.json` al estado original, conservando sus 22 productos y sus cuatro categorías iniciales.

Con esta implementación, el módulo de categorías utiliza una estructura más organizada, reutilizable y fácil de mantener.

### 7.8. Refactorización del módulo de favoritos: Favorite Repository y Favorite Service

#### Problemas identificados

En la implementación original de `FavoritesResource` se encontraron varios problemas relacionados con la persistencia y la organización del código:

- El recurso utilizaba un archivo `favorites.json` independiente que no existía en el proyecto.
- Los favoritos se encontraban definidos dentro de `db.json`, por lo que existía una inconsistencia en la ubicación de los datos.
- El método DELETE invocaba una operación `save_favorites()` inexistente en `DatabaseConnection`, ocasionando errores HTTP 500.
- El recurso concentraba responsabilidades relacionadas con la recepción de solicitudes, las reglas de negocio y el acceso a los datos.
- No existía una validación adecuada para evitar el registro duplicado de un mismo favorito.

#### Solución implementada

Se aplicaron los patrones Repository y Service Layer, reutilizando la infraestructura de persistencia JSON y la organización arquitectónica implementada en los módulos anteriores.

**1. FavoriteRepository**

Se creó `repositories/favorite_repository.py`, encargado de gestionar las operaciones de persistencia de favoritos.

Se implementaron los siguientes métodos:

- `get_all()`: obtiene todos los favoritos almacenados.
- `add(new_favorite)`: agrega un favorito y persiste los cambios.
- `remove(user_id, product_id)`: elimina el favorito correspondiente al usuario y producto indicados.

El repositorio utiliza `JsonRepository` y centraliza la información en la colección `favorites` del archivo `db.json`. De esta manera, se evita depender de un archivo independiente inexistente.

**2. FavoriteService**

Se creó `services/favorite_service.py` para centralizar las reglas de negocio del módulo.

Sus responsabilidades principales son:

- Consultar todos los favoritos.
- Comprobar si un favorito ya existe para un usuario y producto determinados.
- Evitar registros duplicados.
- Construir los registros de favoritos.
- Delegar las operaciones de persistencia y eliminación al repositorio.

El servicio también permite recibir una instancia de repositorio mediante inyección de dependencias.

**3. Integración con FavoritesResource**

Se modificó `endpoints/favorites.py` para utilizar `FavoriteService`, eliminando el acceso directo a la clase original de persistencia.

Se incorporó el decorador `@require_token` en los métodos GET, POST y DELETE, reutilizando el mecanismo de autenticación desarrollado anteriormente.

Se conservaron la ruta `/favorites`, los métodos HTTP y la estructura general de las operaciones del recurso.

#### Pruebas funcionales realizadas en Postman

| Prueba | Resultado esperado | Resultado obtenido |
|---|---|---|
| Consultar favoritos inicialmente vacíos | 200 OK | Correcto |
| Crear un favorito | 201 Created | Correcto |
| Registrar nuevamente el mismo favorito | 400 Bad Request | Correcto |
| Consultar favoritos después de la creación | 200 OK | Correcto |
| Eliminar un favorito existente | 200 OK | Correcto |
| Verificar la eliminación | 200 OK | Correcto |
| Eliminar un favorito inexistente | 404 Not Found | Correcto |
| Consultar favoritos sin token | 401 Unauthorized | Correcto |

#### Evidencias

Las pruebas funcionales se documentaron mediante las siguientes capturas:

- EV-45: consulta inicial de favoritos.
- EV-46: creación de un favorito.
- EV-47: validación de favorito duplicado.
- EV-48: consulta de favoritos después de la creación.
- EV-49: eliminación de un favorito.
- EV-50: verificación de eliminación.
- EV-51: intento de eliminar un favorito inexistente.
- EV-52: protección del endpoint sin token.

Todas las capturas se encuentran en `docs/evidencias/03_refactorizacion/`.

#### Resultado de la refactorización

La implementación permitió corregir los problemas de persistencia y eliminación identificados en el módulo original. También se centralizaron las reglas de negocio y se separaron las responsabilidades del recurso HTTP, el servicio y el repositorio.

Las pruebas confirmaron que los favoritos pueden crearse, consultarse y eliminarse correctamente, que no se permiten registros duplicados y que las solicitudes sin autenticación reciben una respuesta HTTP 401.

Al finalizar las pruebas se restauró el archivo `db.json` al estado original, verificando que conservara sus 22 productos, cuatro categorías y una colección de favoritos vacía.

Con esta implementación, los módulos de productos, categorías y favoritos utilizan una arquitectura coherente basada en Repository y Service Layer, mientras que la autenticación se centraliza mediante Decorator.

# 8. Pruebas y validación final

Una vez implementados los patrones de diseño, se realizaron pruebas funcionales mediante Postman para verificar que los cambios conservaran el comportamiento esperado de la API y corrigieran los problemas identificados durante el diagnóstico inicial.

Las pruebas se ejecutaron sobre los endpoints de autenticación, productos, categorías y favoritos. También se verificaron las operaciones de creación, consulta, eliminación, persistencia de datos y control de acceso.

## 8.1. Pruebas de autenticación

Se verificó el funcionamiento del proceso de inicio de sesión y la protección de los recursos mediante el decorador `@require_token`.

Los resultados fueron los siguientes:

| Escenario | Resultado esperado | Resultado obtenido |
|---|---|---|
| Inicio de sesión con credenciales válidas | 200 OK | 200 OK |
| Consulta de productos sin token | 401 Unauthorized | 401 Unauthorized |
| Consulta de productos con token válido | 200 OK | 200 OK |
| Consulta de categorías sin token | 401 Unauthorized | 401 Unauthorized |
| Consulta de favoritos sin token | 401 Unauthorized | 401 Unauthorized |

Las pruebas confirmaron que los recursos protegidos rechazan las solicitudes sin autorización y permiten el acceso cuando se proporciona el token válido.

## 8.2. Pruebas del módulo de productos

Se verificaron las operaciones principales del módulo:

- Consulta general de productos.
- Filtrado de productos por categoría.
- Consulta de un producto mediante su identificador.
- Respuesta 404 cuando el producto solicitado no existe.
- Creación de un producto y verificación de su persistencia.

Las pruebas permitieron comprobar la integración entre `ProductsResource`, `ProductService` y `ProductRepository`.

## 8.3. Pruebas del módulo de categorías

Se realizaron pruebas para comprobar:

- Consulta de todas las categorías.
- Consulta de una categoría por identificador.
- Respuesta 404 para identificadores inexistentes.
- Creación de nuevas categorías.
- Rechazo de categorías duplicadas.
- Eliminación de categorías existentes.
- Verificación de la eliminación mediante una nueva consulta.

Los resultados confirmaron que las operaciones de categorías se ejecutan correctamente mediante `CategoryService` y `CategoryRepository`.

## 8.4. Pruebas del módulo de favoritos

Se verificaron los siguientes escenarios:

- Consulta inicial de favoritos.
- Registro de un producto como favorito.
- Rechazo del registro duplicado.
- Consulta para comprobar la persistencia del favorito.
- Eliminación de un favorito existente.
- Respuesta 404 al intentar eliminar un favorito inexistente.
- Verificación de la eliminación mediante una nueva consulta.

Estas pruebas permitieron comprobar la corrección del error original de eliminación y la persistencia de los datos en `db.json`.

## 8.5. Evidencias y resultado general

Las pruebas funcionales se documentaron mediante capturas de pantalla de Postman, organizadas en las carpetas de evidencias del proyecto.

Las evidencias EV-53 a EV-64 corresponden a la validación integral final de autenticación, productos, categorías y favoritos.

Al finalizar las pruebas, se verificó el estado de los datos:

| Colección | Registros |
|---|---:|
| Productos | 22 |
| Categorías | 4 |
| Favoritos | 0 |

**Detalle de las evidencias finales:**

- **EV-53:** Autenticación mediante `POST /auth`.
- **EV-54:** Consulta de productos sin token (401).
- **EV-55:** Consulta de productos con token válido (200).
- **EV-56:** Filtrado de productos por categoría (200).
- **EV-57:** Consulta de categorías sin token (401).
- **EV-58:** Consulta de categorías con token válido (200).
- **EV-59:** Consulta de favoritos sin token (401).
- **EV-60:** Consulta de favoritos con token válido y lista vacía (200).
- **EV-61:** Creación de un favorito (201).
- **EV-62:** Verificación de persistencia del favorito creado.
- **EV-63:** Eliminación del favorito (200).
- **EV-64:** Verificación de la eliminación del favorito y lista vacía.

Los datos temporales utilizados durante las pruebas fueron eliminados y se restauró el estado original de `db.json`.

En general, las pruebas confirmaron que la aplicación conserva sus operaciones principales, centraliza la autenticación, separa las responsabilidades de acceso a datos y lógica de negocio, y corrige los errores identificados en la implementación original.

# 9. Comparación antes y después

La refactorización permitió mejorar la organización interna de la aplicación REST sin cambiar su propósito principal ni las operaciones que ofrece al usuario.

A continuación, se presenta una comparación entre la implementación original y la solución refactorizada.

## 9.1. Arquitectura original (antes de la refactorización)

La arquitectura original concentraba varias responsabilidades en los recursos HTTP. Estos accedían directamente a los archivos JSON y gestionaban operaciones de consulta, validación y persistencia.

Además, la autenticación no se aplicaba de manera uniforme en todos los endpoints y el módulo de favoritos presentaba una inconsistencia en la ubicación de sus datos.

```mermaid
flowchart TD
    A[Cliente HTTP / Postman] --> B[Aplicación Flask]
    B --> C[ProductsResource]
    B --> D[CategoriesResource]
    B --> E[FavoritesResource]

    C --> F[DatabaseConnection]
    D --> F
    E --> G[DatabaseConnection de favoritos]

    F --> H[(db.json)]
    G --> I[(favorites.json)]

    C -.-> J[Autenticación no uniforme]
    D -.-> J
    E -.-> J
```

## 9.2. Arquitectura refactorizada (después)

La arquitectura refactorizada distribuye las responsabilidades en capas. Los recursos HTTP reciben las solicitudes y delegan las operaciones a los servicios. Los servicios contienen las reglas de negocio y utilizan repositorios para acceder a los datos. El repositorio genérico centraliza la lectura y escritura de archivos JSON.

El decorador `@require_token` protege los métodos de los recursos antes de ejecutar sus operaciones.

```mermaid
flowchart TD
    A[Cliente HTTP / Postman] --> B[Aplicacion Flask / app.py]

    B --> C[ProductsResource]
    B --> D[CategoriesResource]
    B --> E[FavoritesResource]

    C --> F[ProductService]
    D --> G[CategoryService]
    E --> H[FavoriteService]

    F --> I[ProductRepository]
    G --> J[CategoryRepository]
    H --> K[FavoriteRepository]

    I --> L[JsonRepository]
    J --> L
    K --> L

    L --> M[(db.json)]

    N[require_token] -.-> C
    N -.-> D
    N -.-> E
```

## 9.3. Comparación de la arquitectura

| Aspecto | Antes de la refactorización | Después de la refactorización |
|---|---|---|
| Acceso a datos | Los recursos accedían directamente a archivos JSON mediante `DatabaseConnection`. | Se centralizó el acceso a los archivos mediante repositorios. |
| Persistencia | Existían inconsistencias en la lectura y escritura de datos. | Se implementó `JsonRepository` para centralizar las operaciones de lectura y escritura JSON. |
| Lógica de negocio | Parte de la lógica estaba concentrada en los recursos de la API. | Se trasladó a clases de servicio independientes. |
| Autenticación | La validación del token estaba dispersa y presentaba inconsistencias. | Se centralizó mediante el decorador `@require_token`. |
| Productos | El recurso concentraba operaciones de consulta y creación. | Se separaron las responsabilidades entre `ProductsResource`, `ProductService` y `ProductRepository`. |
| Categorías | Existían problemas con duplicados, identificadores y eliminación. | Se implementaron `CategoryService` y `CategoryRepository` para gestionar las operaciones. |
| Favoritos | La persistencia y eliminación presentaban errores. | Se implementaron `FavoriteService` y `FavoriteRepository`, integrados con `db.json`. |

## 9.4. Comparación de responsabilidades

La arquitectura original presentaba un mayor acoplamiento entre los recursos REST y el mecanismo de persistencia. Esto dificultaba identificar dónde se encontraba cada responsabilidad y aumentaba la complejidad del mantenimiento.

Con la refactorización se establecieron tres niveles principales:

- **Endpoints:** reciben las solicitudes HTTP y construyen las respuestas.
- **Services:** contienen y coordinan la lógica de negocio.
- **Repositories:** gestionan la lectura, escritura y consulta de los datos.

El patrón Decorator complementa esta estructura al centralizar la validación de autenticación antes de ejecutar los métodos protegidos.

## 9.5. Beneficios obtenidos

Los principales beneficios observados fueron:

1. Mayor separación de responsabilidades entre las capas de la aplicación.
2. Reducción del acoplamiento entre los recursos y los archivos JSON.
3. Reutilización del mecanismo de autenticación.
4. Centralización de las operaciones de persistencia.
5. Corrección de errores funcionales en los módulos de categorías y favoritos.
6. Mayor facilidad para localizar y modificar la lógica de cada módulo.

## 9.6. Consideraciones y limitaciones

Aunque la refactorización mejoró la organización del código, la aplicación conserva algunas características de su implementación original.

La persistencia continúa realizándose mediante archivos JSON, por lo que la solución no incorpora las ventajas de una base de datos relacional ni mecanismos avanzados de concurrencia.

Además, no se realizó una medición cuantitativa del rendimiento antes y después de la refactorización. Por esta razón, las mejoras descritas se refieren principalmente a la estructura, organización y comportamiento funcional del software.

# 10. Conclusiones y reflexión técnica

## 10.1. Conclusiones

El desarrollo de esta actividad permitió comprender la importancia de aplicar patrones de diseño para mejorar la organización, mantenibilidad y separación de responsabilidades en un proyecto de software existente.

Durante el diagnóstico inicial se identificaron problemas relacionados con el acoplamiento entre los recursos REST y la persistencia, la concentración de lógica de negocio, la duplicación de responsabilidades y los errores en las operaciones de categorías y favoritos.

La implementación del patrón Repository permitió centralizar el acceso a los archivos JSON, mientras que Service Layer facilitó la separación de la lógica de negocio respecto de los endpoints. Por su parte, Decorator permitió reutilizar y centralizar la validación del token de autenticación.

La aplicación de estas soluciones en los módulos de productos, categorías y favoritos permitió corregir problemas funcionales y establecer una estructura más organizada. Las pruebas realizadas en Postman confirmaron que las operaciones principales continuaron funcionando después de los cambios.

En conclusión, los patrones de diseño no deben aplicarse únicamente por cumplir una estructura teórica, sino cuando ofrecen una solución concreta a un problema identificado en el software.

## 10.2. Reflexión sobre el aprendizaje

Uno de los aprendizajes más importantes fue comprender que refactorizar no consiste simplemente en cambiar nombres de clases o mover instrucciones entre archivos. Es necesario analizar primero el comportamiento del sistema, identificar los problemas y aplicar soluciones que mantengan la funcionalidad existente.

El aspecto más sencillo fue reconocer la utilidad de separar las operaciones de acceso a datos mediante repositorios, una vez comprendida la estructura del proyecto.

Uno de los mayores desafíos fue integrar los cambios sin afectar el funcionamiento de los endpoints. También fue necesario revisar cuidadosamente la persistencia de los datos y comprobar mediante pruebas que los errores originales realmente hubieran sido corregidos.

La utilización de Git permitió mantener un historial de los avances y trabajar en una rama independiente de la versión original. Asimismo, Postman facilitó la comprobación de las respuestas HTTP y el comportamiento de cada operación.

Finalmente, esta actividad permitió fortalecer la comprensión de los patrones Repository, Service Layer y Decorator, así como reconocer la importancia de realizar un diagnóstico previo, implementar cambios graduales y validar cada modificación antes de continuar.

# 11. Referencias bibliográficas

Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design patterns: Elements of reusable object-oriented software*. Addison-Wesley.

Martin, R. C. (2003). *Agile software development: Principles, patterns, and practices*. Prentice Hall.

Pallets Projects. (s. f.). *Flask documentation*. https://flask.palletsprojects.com/

Python Software Foundation. (s. f.). *Python documentation*. https://docs.python.org/3/

Flask-RESTful. (s. f.). *Flask-RESTful documentation*. https://flask-restful.readthedocs.io/

Postman. (s. f.). *Postman documentation*. https://learning.postman.com/docs/

Git. (s. f.). *Git documentation*. https://git-scm.com/doc