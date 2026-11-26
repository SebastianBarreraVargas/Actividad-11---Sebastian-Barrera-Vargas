from abc import ABC, abstractmethod


class LoanRepository(ABC):
    @abstractmethod
    def add(self, user, book):
        pass

    @abstractmethod
    def remove(self, user, book):
        pass

    @abstractmethod
    def books_of(self, user):
        pass


class InMemoryLoanRepository(LoanRepository):
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._loans = {}
        return cls._instance

    def add(self, user, book):
        if user not in self._loans:
            self._loans[user] = []
        self._loans[user].append(book)

    def remove(self, user, book):
        if user in self._loans and book in self._loans[user]:
            self._loans[user].remove(book)

    def books_of(self, user):
        return list(self._loans.get(user, []))
