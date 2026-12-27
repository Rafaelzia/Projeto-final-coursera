"""Calculadora interativa de média aritmética para notas."""

import math


def main():
    notas = []
    print("Calculadora de média aritmética")
    print("Digite uma nota por vez. Pressione Enter sem digitar uma nota para finalizar.\n")

    while True:
        try:
            entrada = input("Nota: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada encerrada.")
            return

        if not entrada:
            break

        try:
            nota = float(entrada.replace(",", "."))
        except ValueError:
            print("Entrada inválida. Digite um número, por exemplo 7.5 ou 7,5.")
            continue

        if not math.isfinite(nota):
            print("Entrada inválida. Digite um número finito.")
            continue

        notas.append(nota)

    if not notas:
        print("Nenhuma nota foi informada; não é possível calcular a média.")
        return

    media = sum(notas) / len(notas)
    print(f"Média de {len(notas)} nota(s): {media:.2f}")


if __name__ == "__main__":
    main()
