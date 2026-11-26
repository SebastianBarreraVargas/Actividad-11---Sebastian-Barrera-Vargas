# Sistema de Biblioteca - Arquitectura de 3 Capas

Modulo de prestamos y devoluciones de una biblioteca universitaria con arquitectura de 3 capas, principios SOLID y patrones de diseno.

## Autor

Sebastian Barrera Vargas - 202308240

## Descripcion

Sistema interactivo de gestion de prestamos de una biblioteca universitaria. Permite registrar usuarios (estudiantes, docentes, invitados), registrar libros, realizar prestamos y devoluciones, y gestionar listas de espera con notificaciones automaticas.

## Requisitos

- Python 3.8 o superior

No se requieren dependencias externas.

## Ejecucion

```
python main.py
```

## Arquitectura de 3 Capas

```
Actividad 11 - Sebastian Barrera Vargas/
|
|-- presentacion/              <- Capa de Presentacion
|   |-- __init__.py
|   |-- ui.py                  <- Interfaz de usuario (menu interactivo)
|
|-- negocio/                   <- Capa de Logica de Negocio
|   |-- __init__.py
|   |-- modelos.py             <- Entidades (Book, User) y Factory Method (UserCreator)
|   |-- servicio.py            <- Servicio principal (LibraryService)
|   |-- notificadores.py       <- Interfaz Notifier y notificadores concretos
|   |-- decoradores.py         <- Patron Decorator (TimestampNotifier, UrgentNotifier)
|   |-- observadores.py        <- Patron Observer (BookReturnObserver, WaitList)
|
|-- datos/                     <- Capa de Acceso a Datos
|   |-- __init__.py
|   |-- repositorio.py         <- Interfaz LoanRepository y Singleton InMemoryLoanRepository
|
|-- main.py                    <- Punto de entrada (ensambla las 3 capas)
|-- README.md
```

### Capa de Presentacion (presentacion/)

Encargada de la interaccion con el usuario a traves de un menu interactivo en terminal. No contiene logica de negocio ni acceso a datos.

### Capa de Logica de Negocio (negocio/)

Contiene las entidades del dominio, las reglas de prestamo, los patrones de diseno y la logica de notificaciones.

### Capa de Acceso a Datos (datos/)

Gestiona la persistencia de los prestamos. Implementa el patron Singleton para garantizar una unica instancia del repositorio.

## Patrones de Diseno Implementados

### Creacional: Factory Method

La clase abstracta UserCreator declara el metodo de fabricacion create_user y la logica comun register. Los ConcreteCreators (StudentCreator, TeacherCreator, GuestCreator) deciden que clase concreta instanciar.

### Creacional: Singleton

InMemoryLoanRepository usa el patron Singleton para garantizar que exista una unica instancia del repositorio de prestamos en toda la aplicacion.

### Estructural: Decorator

NotifierDecorator envuelve un Notifier existente y le agrega funcionalidad. TimestampNotifier agrega la hora al mensaje. UrgentNotifier agrega el prefijo URGENTE. Se pueden apilar dinamicamente.

### Comportamiento: Observer

LibraryService actua como Subject con metodos add_observer y remove_observer. BookReturnObserver es la interfaz Observer. WaitList es el ConcreteObserver que notifica a los usuarios en espera cuando se devuelve un libro.

## Principios SOLID

- SRP: Cada clase tiene una unica responsabilidad.
- OCP: Se pueden agregar nuevos tipos de usuario, notificadores u observadores sin modificar las clases existentes.
- LSP: Student, Teacher y Guest son sustituibles donde se espera un User.
- ISP: Las interfaces (Notifier, LoanRepository, BookReturnObserver) son pequenas y especificas.
- DIP: LibraryService depende de abstracciones (LoanRepository, Notifier, BookReturnObserver), no de implementaciones concretas.

## Dependencias entre capas

```
presentacion/ --> negocio/ --> datos/
```

La capa de presentacion depende de la capa de negocio. La capa de negocio depende de la capa de datos (a traves de abstracciones). La capa de datos no depende de ninguna otra capa.
