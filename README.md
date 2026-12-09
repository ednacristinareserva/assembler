# Assembler — Montador Hack

## 1. Sobre o projeto

Este projeto consiste no desenvolvimento de um montador (Assembler) para a linguagem Assembly Hack, responsável por traduzir arquivos `.asm` em arquivos `.hack`, contendo instruções em código de máquina binário de 16 bits.

O desenvolvimento foi realizado em duas etapas:

- **Etapa 1:** tradução de programas sem símbolos, utilizando instruções A numéricas e instruções C.
- **Etapa 2:** implementação completa do montador, incluindo símbolos predefinidos, rótulos, variáveis e processamento em duas passagens.

## 2. Integrantes

- **Edna Cristina Durans Santos** — Matrícula: 20260038268
- **Cleila Monteiro Dutra Galiz** — Matrícula: 2023027500

## 3. Tecnologias utilizadas

- **Linguagem:** Python
- **Versão:** Python 3.10.11

## 4. Estrutura do projeto

```text
assembler/
├── code/
│   ├── __init__.py
│   └── code.py
├── main/
│   ├── __init__.py
│   └── main.py
├── parser/
│   ├── __init__.py
│   └── parser.py
├── symbol_table/
│   ├── __init__.py
│   └── symbol_table.py
├── tests/
│   ├── Add.asm
│   ├── Add.hack
│   ├── MaxL.asm
│   ├── MaxL.hack
│   ├── RectL.asm
│   ├── RectL.hack
│   ├── PongL.asm
│   ├── PongL.hack
│   ├── Max.asm
│   ├── Max.hack
│   ├── Rect.asm
│   ├── Rect.hack
│   ├── Pong.asm
│   └── Pong.hack
├── .gitignore
└── README.md
```

## 5. Como executar

É necessário ter o Python 3 instalado.

Na raiz do projeto, execute o comando:

```powershell
python -m main.main caminho/arquivo.asm
```

O montador recebe o caminho do arquivo Assembly (`.asm`) como argumento e gera automaticamente o arquivo de saída `.hack` no mesmo diretório e com o mesmo nome-base.

**Exemplos de execução:**

```powershell
python -m main.main tests/Add.asm
python -m main.main tests/MaxL.asm
python -m main.main tests/RectL.asm
python -m main.main tests/PongL.asm
python -m main.main tests/Max.asm
python -m main.main tests/Rect.asm
python -m main.main tests/Pong.asm
```

## 6. Testes

Os testes foram realizados com os programas do Project 06 do Nand2Tetris.

Os arquivos `.hack` gerados foram comparados com as saídas do Assembler oficial do Nand2Tetris, apresentando resultados idênticos.

| **Etapa** | **Programa** | **Comparação com Assembler oficial** | **CPU Emulator** |
|---|---|---|---|
| 1 | Add.asm | Aprovado | Aprovado |
| 1 | MaxL.asm | Aprovado | Aprovado |
| 1 | RectL.asm | Aprovado | Aprovado |
| 1 | PongL.asm | Aprovado | Aprovado |
| 2 | Max.asm | Aprovado | Aprovado |
| 2 | Rect.asm | Aprovado | Aprovado |
| 2 | Pong.asm | Aprovado | Aprovado |

**Comparação adicional entre as etapas:**

Os arquivos `.hack` gerados na Etapa 2 (`Max.hack`, `Rect.hack` e `Pong.hack`) foram comparados com os respectivos arquivos da Etapa 1 (`MaxL.hack`, `RectL.hack` e `PongL.hack`). Todas as comparações apresentaram resultados idênticos.

**Validação no CPU Emulator:**

- **Add:** resultado 5 armazenado em RAM[0].
- **Max e MaxL:** o maior dos valores inseridos em RAM[0] e RAM[1] é armazenado em RAM[2].
- **Rect e RectL:** retângulo exibido na tela com RAM[0] configurada para 16.
- **Pong e PongL:** jogo executado e controles pelas setas do teclado funcionando.

**Resultado final:** 7 de 7 programas aprovados na comparação com o Assembler oficial e na execução no CPU Emulator.

## 🎥 Vídeo de Apresentação

O vídeo apresenta a arquitetura do montador, as duas etapas de implementação e a validação dos programas de teste.

[Assistir ao vídeo de apresentação — Google Drive](https://drive.google.com/drive/folders/13MOsS-Vv80dUl85-YF3DnvVeaB6SUHsk)
