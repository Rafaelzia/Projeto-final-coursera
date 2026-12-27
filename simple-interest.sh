#!/usr/bin/env bash
set -euo pipefail

read_number() {
    local prompt="$1"
    local value

    while true; do
        if ! read -r -p "$prompt" value; then
            printf '\nEntrada encerrada.\n' >&2
            return 1
        fi

        if [[ "$value" =~ ^([0-9]+([.,][0-9]+)?|[.,][0-9]+)$ ]]; then
            printf '%s\n' "${value//,/.}"
            return 0
        fi

        printf 'Entrada inválida. Informe um número não negativo, por exemplo 100 ou 10,5.\n' >&2
    done
}

capital="$(read_number 'Capital: ')"
taxa="$(read_number 'Taxa de juros (% por período): ')"
periodo="$(read_number 'Período (unidade compatível com a taxa): ')"

LC_NUMERIC=C awk -v capital="$capital" -v taxa="$taxa" -v periodo="$periodo" '
    BEGIN {
        juros = capital * taxa * periodo / 100
        montante = capital + juros
        printf "Juros simples: %.2f\nMontante total: %.2f\n", juros, montante
    }
'
