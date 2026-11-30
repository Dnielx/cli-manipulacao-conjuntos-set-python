<div align="center">

# 🧮 Operações com Conjuntos em Python (`CLI`)

**Aplicação interativa de linha de comando para manipulação de estruturas `set`, cálculo de união, interseção e atualização dinâmica de elementos.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-2EA44F?style=for-the-badge&logo=gnubash&logoColor=white)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-007EC6?style=for-the-badge)

</div>

</div>

---

## 📌 Sobre o Projeto

Este projeto consiste em uma ferramenta **CLI (Command-Line Interface)** desenvolvida em Python para consolidar, na prática, a manipulação de coleções do tipo `set`, funções com argumentos variáveis e controle de fluxo no terminal.

---

## ⚙️ Funcionalidades

| Etapa | Recurso | Descrição |
| :---: | :--- | :--- |
| **1** | **📥 Preenchimento Inicial** | Popula `conjunto_a`, `conjunto_b` e `conjunto_c` com 4 inteiros cada via `input()` e `.add()`. |
| **2** | **🔗 União Inicial** | Combina os três conjuntos utilizando `.union()` e exibe o resultado consolidado. |
| **3** | **✂️ Menu de Interseção** | Permite calcular a interseção entre pares (`AB`, `AC`, `BC`) ou encerrar a etapa com `NOT`. |
| **4** | **➕ Atualização Dinâmica** | Adiciona novos números em `conj_a`, `conj_b` ou `conj_c` em loop até digitar `not`. |
| **5** | **🏁 União Final** | Recalcula e apresenta a união atualizada de todos os conjuntos após as modificações. |

---

## 🧠 Conceitos Praticados

- **🧩 Estruturas `set`:** armazenamento de valores sem duplicatas e operações de teoria dos conjuntos (`.add()`, `.union()` e `.intersection()`).
- **📦 Funções Variádicas (`*args`):** uso de `*outros` em `juntar()` e `interc()` para receber múltiplos conjuntos dinamicamente.
- **🗺️ Mapeamento com `dict`:** associação entre identificadores em texto (`"conjunto_a"`, `"conjunto_b"`, `"conjunto_c"`) e os objetos `set` reais.
- **🔄 Controle de Fluxo:** laços `for` para entrada fixa, `while True` com `break` para menus interativos e condicionais `if`/`elif`/`else`.
- **🧹 Normalização de Strings:** tratamento de entradas com `.strip()`, `.lower()` e `.upper()` para evitar erros de digitação.

---

## 🚀 Como Executar

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/cli-manipulacao-conjuntos-python.git](https://github.com/seu-usuario/cli-manipulacao-conjuntos-python.git)
