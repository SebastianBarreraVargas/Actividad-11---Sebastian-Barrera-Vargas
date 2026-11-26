from negocio.modelos import Book, StudentCreator, TeacherCreator, GuestCreator
from negocio.servicio import LibraryService
from negocio.observadores import WaitList


class LibraryUI:
    def __init__(self, service, waitlist):
        self._service = service
        self._waitlist = waitlist
        self._users = {}
        self._books = {}
        self._creators = {
            "1": ("estudiante", StudentCreator()),
            "2": ("docente", TeacherCreator()),
            "3": ("invitado", GuestCreator()),
        }

    def run(self):
        print("=" * 60)
        print("  SISTEMA DE BIBLIOTECA - ARQUITECTURA DE 3 CAPAS")
        print("=" * 60)
        while True:
            print("\n--- MENU PRINCIPAL ---")
            print("1. Registrar usuario")
            print("2. Registrar libro")
            print("3. Prestar libro")
            print("4. Devolver libro")
            print("5. Agregar a lista de espera")
            print("6. Ver usuarios registrados")
            print("7. Ver libros registrados")
            print("8. Salir")
            option = input("Seleccione una opcion: ").strip()

            if option == "1":
                self._register_user()
            elif option == "2":
                self._register_book()
            elif option == "3":
                self._borrow_book()
            elif option == "4":
                self._return_book()
            elif option == "5":
                self._add_to_waitlist()
            elif option == "6":
                self._show_users()
            elif option == "7":
                self._show_books()
            elif option == "8":
                print("Saliendo del sistema.")
                break
            else:
                print("Opcion no valida.")

    def _register_user(self):
        print("\nTipo de usuario:")
        print("1. Estudiante")
        print("2. Docente")
        print("3. Invitado")
        user_type = input("Seleccione tipo: ").strip()
        if user_type not in self._creators:
            print("Tipo no valido.")
            return
        name = input("Nombre: ").strip()
        if not name:
            print("Nombre no puede estar vacio.")
            return
        email = input("Email: ").strip()
        if not email:
            print("Email no puede estar vacio.")
            return
        label, creator = self._creators[user_type]
        user = creator.register(name, email)
        self._users[name.lower()] = user
        print(f"  -> {user} | max prestamos: {user.max_loans()}, dias: {user.loan_days()}")

    def _register_book(self):
        title = input("\nTitulo del libro: ").strip()
        if not title:
            print("Titulo no puede estar vacio.")
            return
        isbn = input("ISBN: ").strip()
        if not isbn:
            print("ISBN no puede estar vacio.")
            return
        book = Book(title, isbn)
        self._books[title.lower()] = book
        print(f"  Libro registrado: {book}")

    def _find_user(self):
        name = input("Nombre del usuario: ").strip().lower()
        user = self._users.get(name)
        if not user:
            print("  Usuario no encontrado.")
        return user

    def _find_book(self):
        title = input("Titulo del libro: ").strip().lower()
        book = self._books.get(title)
        if not book:
            print("  Libro no encontrado.")
        return book

    def _borrow_book(self):
        print("\n--- PRESTAR LIBRO ---")
        user = self._find_user()
        if not user:
            return
        book = self._find_book()
        if not book:
            return
        self._service.borrow(user, book)

    def _return_book(self):
        print("\n--- DEVOLVER LIBRO ---")
        user = self._find_user()
        if not user:
            return
        book = self._find_book()
        if not book:
            return
        self._service.give_back(user, book)

    def _add_to_waitlist(self):
        print("\n--- AGREGAR A LISTA DE ESPERA ---")
        user = self._find_user()
        if not user:
            return
        book = self._find_book()
        if not book:
            return
        self._waitlist.add(user, book)

    def _show_users(self):
        if not self._users:
            print("\n  No hay usuarios registrados.")
            return
        print("\n--- USUARIOS REGISTRADOS ---")
        for user in self._users.values():
            print(f"  {user} | max prestamos: {user.max_loans()}, dias: {user.loan_days()}")

    def _show_books(self):
        if not self._books:
            print("\n  No hay libros registrados.")
            return
        print("\n--- LIBROS REGISTRADOS ---")
        for book in self._books.values():
            print(f"  {book} | ISBN: {book.isbn}")
