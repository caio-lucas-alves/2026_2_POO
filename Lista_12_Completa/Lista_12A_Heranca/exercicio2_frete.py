from decimal import Decimal

class Frete:
    def __init__(self, d: float, p: float):
        if d <= 0 or p <= 0:
            raise ValueError("A distância e o peso devem ser maiores que zero.")
        self.__distancia = float(d)
        self.__peso = float(p)

    def GetDistancia(self) -> float:
        return self.__distancia

    def GetPeso(self) -> float:
        return self.__peso

    def ValorFrete(self) -> float:
        return round(0.01 * self.__peso * self.__distancia, 2)

    def ToString(self) -> str:
        return (
            f"Frete [Distância = {self.__distancia:.2f} Km, Peso = {self.__peso:.2f} Kg, "
            f"Valor = R$ {self.ValorFrete():.2f}]"
        )

    def __str__(self) -> str:
        return self.ToString()


class FreteExpresso(Frete):
    def __init__(self, d: float, p: float, s: Decimal):
        super().__init__(d, p)
        seguro_decimal = Decimal(str(s))
        if seguro_decimal < 0:
            raise ValueError("O valor do seguro não pode ser negativo.")
        self.__seguro = seguro_decimal

    def GetSeguro(self) -> Decimal:
        return self.__seguro

    def ValorFrete(self) -> float:
        valor_base = super().ValorFrete()
        acrescimo_seguro = float(self.__seguro * Decimal("0.01"))
        return round((2 * valor_base) + acrescimo_seguro, 2)

    def ToString(self) -> str:
        return (
            f"FreteExpresso [Distância = {self.GetDistancia():.2f} Km, "
            f"Peso = {self.GetPeso():.2f} Kg, Seguro = R$ {self.__seguro:.2f}, "
            f"Valor = R$ {self.ValorFrete():.2f}]"
        )


def main():
    frete_comum = Frete(150.0, 20.0)
    frete_expresso = FreteExpresso(150.0, 20.0, Decimal("1000.00"))

    for frete in [frete_comum, frete_expresso]:
        print(frete.ToString())
        print(f"Valor calculado: R$ {frete.ValorFrete():.2f}")
        print()


if __name__ == "__main__":
    main()
