import math

class Retangulo:
    def __init__(self, b: float, h: float):
        if b <= 0 or h <= 0:
            raise ValueError("A base e a altura devem ser maiores que zero.")
        self.__b = float(b)
        self.__h = float(h)

    def GetBase(self) -> float:
        return self.__b

    def GetAltura(self) -> float:
        return self.__h

    def CalcArea(self) -> float:
        return self.__b * self.__h

    def CalcDiagonal(self) -> float:
        return math.hypot(self.__b, self.__h)

    def ToString(self) -> str:
        return (
            f"Retângulo [Base = {self.__b:.2f}, Altura = {self.__h:.2f}, "
            f"Área = {self.CalcArea():.2f}, Diagonal = {self.CalcDiagonal():.2f}]"
        )

    def __str__(self) -> str:
        return self.ToString()


class Quadrado(Retangulo):
    def __init__(self, l: float):
        super().__init__(l, l)

    def ToString(self) -> str:
        return (
            f"Quadrado [Lado = {self.GetBase():.2f}, "
            f"Área = {self.CalcArea():.2f}, Diagonal = {self.CalcDiagonal():.2f}]"
        )


def main():
    r = Retangulo(3.0, 4.0)
    q = Quadrado(5.0)

    print(r.ToString())
    print(f"Base: {r.GetBase():.2f} | Altura: {r.GetAltura():.2f}")
    print(f"Área: {r.CalcArea():.2f} | Diagonal: {r.CalcDiagonal():.2f}")
    print()
    print(q.ToString())
    print(f"Lado: {q.GetBase():.2f}")
    print(f"Área: {q.CalcArea():.2f} | Diagonal: {q.CalcDiagonal():.2f}")


if __name__ == "__main__":
    main()
