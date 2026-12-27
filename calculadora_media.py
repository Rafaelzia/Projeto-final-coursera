"""Calculadora de média aritmética."""


def calculate_average(values):
    """Retorna a média de uma sequência não vazia de valores numéricos."""
    numbers = [float(value) for value in values]
    if not numbers:
        raise ValueError("Informe pelo menos um número.")
    return sum(numbers) / len(numbers)


def main():
    raw_values = input("Digite os números separados por espaços: ")
    try:
        values = raw_values.split()
        average = calculate_average(values)
    except ValueError as error:
        print(f"Entrada inválida: {error}")
        return

    print(f"Média: {average:g}")


if __name__ == "__main__":
    main()
