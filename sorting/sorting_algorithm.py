from abc import ABC, abstractmethod


class SortingAlgorithm(ABC):
    @abstractmethod
    def sort(self, data: list) -> list:
        pass