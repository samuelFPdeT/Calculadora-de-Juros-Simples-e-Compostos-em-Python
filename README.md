# Calculadora de Juros Simples e Compostos em Python

Projeto desenvolvido em Python para calcular **Juros Simples** e **Juros Compostos** diretamente pelo terminal, com suporte à conversão de unidades de tempo e menu interativo.

---

## Funcionalidades

* **Cálculo de Juros Simples:** calcula juros e montante a partir do capital, taxa e tempo.
* **Cálculo de Juros Compostos:** calcula montante e juros acumulados com capitalização composta.
* **Conversão de tempo automática:** aceita entrada em **(M)eses**, **(A)nos** (convertido para meses) ou **(D)ias** (base de 30 dias/mês).
* **Entradas flexíveis:**
  * Aceita vírgula ou ponto como separador decimal (ex.: `1000,50` ou `1000.50`).
  * Aceita letras maiúsculas ou minúsculas na seleção de modo e unidade de tempo.
* **Formatação monetária:** exibe os valores de juros e montante formatados em reais (`R$ 0.00`).
* **Menu contínuo:** permite voltar para a seleção de modo, repetir cálculos no mesmo modo ou encerrar o programa sem precisar reiniciá-lo.

---

## Fórmulas Utilizadas

* **Juros Simples:**
  $$J = C \cdot i \cdot t$$
  $$M = C + J$$

* **Juros Compostos:**
  $$M = C \cdot (1 + i)^t$$
  $$J = M - C$$

Onde:
* $C$ = Capital inicial
* $i$ = Taxa de juros (em decimal, ex.: `0.01` = 1%)
* $t$ = Tempo (convertido para meses)
* $J$ = Juros
* $M$ = Montante final

---

## Como Executar

1. Certifique-se de ter o **Python 3** instalado na sua máquina.
2. Clone ou baixe este repositório.
3. Abra o terminal na pasta do projeto e execute:

```bash
python Juros_S_e_C_em.py
