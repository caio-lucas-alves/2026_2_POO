from abc import ABC, abstractmethod
import math

class Figura3D(ABC):
    @abstractmethod
    def GetVolume(self) -> float:
        pass


class Esfera(Figura3D):
    def __init__(self, raio: float):
        if raio <= 0:
            raise ValueError("O raio da esfera deve ser maior que zero.")
        self.__raio = float(raio)

    def GetRaio(self) -> float:
        return self.__raio

    def GetVolume(self) -> float:
        return (4.0 / 3.0) * math.pi * (self.__raio ** 3)

    def __str__(self) -> str:
        return f"Esfera [Raio = {self.__raio:.2f}, Volume = {self.GetVolume():.2f}]"


class Cubo(Figura3D):
    def __init__(self, lado: float):
        if lado <= 0:
            raise ValueError("O lado do cubo deve ser maior que zero.")
        self.__lado = float(lado)

    def GetLado(self) -> float:
        return self.__lado

    def GetVolume(self) -> float:
        return self.__lado ** 3

    def __str__(self) -> str:
        return f"Cubo [Lado = {self.__lado:.2f}, Volume = {self.GetVolume():.2f}]"


def main():
    figuras: list[Figura3D] = [Esfera(3.0), Cubo(4.0)]

    for figura in figuras:
        print(figura)
        print(f"Volume: {figura.GetVolume():.2f}")
        print()


if __name__ == "__main__":
    main()
