from abc import ABC, abstractmethod

class Plugin(ABC):
    name: str

    @abstractmethod
    def render(self):
        pass
