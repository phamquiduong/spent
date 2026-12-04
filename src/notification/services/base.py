from abc import ABC, abstractmethod


class BaseProvider(ABC):
    @staticmethod
    @abstractmethod
    def build_message(template: str) -> str: ...

    @abstractmethod
    def send(self, message: str) -> None: ...


class Notification:
    def __init__(self, *providers: BaseProvider) -> None:
        self._providers = providers

    def send(self, message: str) -> None:
        for provider in self._providers:
            message = provider.build_message(message)
            if message:
                provider.send(message)
