# Projeto MCVPy

Aplicação desktop desenvolvida em Python utilizando Pygame para identificar comandos de um controle USB e exibir automaticamente imagens de acordo com os grupos de botões acionados.

## Funcionalidades

- Leitura de controles USB.
- Identificação de 4 grupos de comandos.
- Exibição automática de 16 combinações de imagens.
- Background diurno e noturno com alternância automática.
- Horário baseado no fuso UTC-3 (Brasília).
- Janela quadrada de 800 × 800 pixels.

## Organização dos grupos

| Grupo | Comandos |
|---|---|
| 1 | Botões de face, analógico direito, R3 e START |
| 2 | R1 e R2 |
| 3 | Direcional digital, analógico esquerdo, L3 e SELECT |
| 4 | L1 e L2 |

## Tecnologias utilizadas

- Python 3.13
- Pygame 2.6.1
- PyInstaller

## Como executar pelo Python

Instale o Python 3.13 e execute:

```powershell
py -3.13 -m pip install -r requirements.txt
py -3.13 main.py
```

## Como gerar o executável

```powershell
py -3.13 -m PyInstaller --onefile --windowed --name ProjetoMCVPy --add-data "imagens;imagens" main.py
```

O executável será gerado na pasta `dist`.

## Estrutura das imagens

A pasta `imagens` deve conter as 16 imagens das combinações, além dos arquivos:

- `diabackground.png`
- `noitebackground.png`

## Autor

Projeto pessoal desenvolvido em Python.