# Informe de refactorización de software
## Aplicación REST de gestión de productos, categorías y favoritos

**Asignatura:** Patrones de Diseño de Software  
**Proyecto:** Actividad 2 – Refactorización de una API REST  
**Lenguaje:** Python  
**Framework:** Flask y Flask-RESTful  
**Estado del documento:** En elaboración  
**Fecha de inicio:** 29 de noviembre de 2026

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

**Evidencias relacionadas:** EV-12 y las capturas correspondientes a la prueba POST de favoritos.

# 5. Análisis y propuesta de solución

Los problemas identificados muestran la necesidad de reorganizar la arquitectura para evitar que los recursos HTTP concentren responsabilidades relacionadas con autenticación, validación, reglas de negocio y persistencia.

La propuesta inicial contempla:

- Centralizar la autenticación.
- Separar el acceso a datos de la lógica de negocio.
- Implementar validaciones consistentes.
- Unificar la persistencia de productos, categorías y favoritos.
- Mejorar el manejo de errores.
- Separar la configuración de la aplicación del registro de rutas.

# 6. Patrones de diseño propuestos

La selección definitiva y su implementación se documentarán después de diseñar la arquitectura objetivo.

Los patrones inicialmente considerados son:

- **Repository:** encapsular el acceso y la persistencia de datos.
- **Decorator:** centralizar la protección de los endpoints mediante autenticación reutilizable.
- **Service Layer:** separar las reglas de negocio de los recursos HTTP.
- **Application Factory:** organizar la creación y configuración de la aplicación Flask.

Cada patrón deberá justificarse mediante su relación con los problemas identificados y las mejoras obtenidas.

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

La integración con los recursos existentes y la migración de las operaciones de persistencia se realizarán progresivamente.

# 8. Pruebas y validación final

*Pendiente de desarrollo.*

Se registrarán las pruebas posteriores a la refactorización, incluyendo autenticación, productos, categorías, favoritos, persistencia y manejo de errores.

# 9. Comparación antes y después

*Pendiente de desarrollo.*

Se comparará la implementación original con la solución refactorizada, considerando calidad del código, separación de responsabilidades, mantenibilidad y comportamiento funcional.

# 10. Conclusiones y reflexión técnica

*Pendiente de desarrollo.*

Se documentarán los aprendizajes obtenidos durante el proceso, los beneficios de los patrones aplicados y las limitaciones de la solución.

# 11. Referencias bibliográficas

*Pendiente de completar con las fuentes técnicas y bibliográficas utilizadas durante el desarrollo.*Get-Item .\docs\INFORME_REFACORIZACION.md | Select-Object Name, Length, LastWriteTime