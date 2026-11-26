from datos.repositorio import InMemoryLoanRepository
from negocio.notificadores import ConsoleNotifier
from negocio.decoradores import TimestampNotifier
from negocio.observadores import WaitList
from negocio.servicio import LibraryService
from presentacion.ui import LibraryUI


def main():
    loans = InMemoryLoanRepository()
    base_notifier = ConsoleNotifier()
    notifier = TimestampNotifier(base_notifier)
    service = LibraryService(loans, notifier)
    waitlist = WaitList(notifier)
    service.add_observer(waitlist)
    ui = LibraryUI(service, waitlist)
    ui.run()


if __name__ == "__main__":
    main()
