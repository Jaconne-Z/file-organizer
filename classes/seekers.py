
from abc import ABC, abstractmethod

class Seeker(ABC):
    def __init__(self, name: str, running: bool = False) -> None:
        self.name = name
        self.running = running

    def on_off(self) -> None:
        match (self.running):
            case True: self.running = False
            case False: self.running = True
    
    @abstractmethod
    def inspect(self):
        pass

    def __str__(self):
        if self.running: activity = "up and running"
        else: activity = "inactive"
        return f"{self.name} is {activity}."
