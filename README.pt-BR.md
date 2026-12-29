# Pixels da Noite Estrelada

Rearranjando os 160 mil pixels das minhas fotos para reconstruir
*A Noite Estrelada*, de Van Gogh — com listas em Python, uma função
de brilho e `sorted` com `key`.

[English version](README.md)

## A ideia

Uma foto doa as **cores**, *A Noite Estrelada* doa o **desenho**.
As duas imagens são ajustadas para 400×400, então cada lado tem
exatamente 160 mil pixels. Os pixels da minha foto são ordenados
pelo brilho e colocados, do mais escuro ao mais claro, nos lugares
mais escuros aos mais claros de *A Noite Estrelada*.

Nenhum pixel é inventado e nenhum se perde: o resultado é feito dos
mesmos 160 mil pixels da foto original, só rearranjados.

## Resultados

### Cacto (Sítio Novo/RN)

| Foto original | Rearranjada como A Noite Estrelada |
|---|---|
| ![Cacto sob céu azul forte](images/cactus.jpg) | ![A Noite Estrelada nas cores do cacto](images/cactus-starry-night.png) |

### Cacto (São Paulo do Potengi/RN)

| Foto original | Rearranjada como A Noite Estrelada |
|---|---|
| ![Cactos verdes no campo](images/cactus-2.jpg) | ![A Noite Estrelada em tons de verde](images/cactus-2-starry-night.png) |

### Praia (Pirangi do Sul/RN)

| Foto original | Rearranjada como A Noite Estrelada |
|---|---|
| ![Praia ao pôr do sol](images/beach.jpg) | ![A Noite Estrelada nas cores do pôr do sol](images/beach-starry-night.png) |

A foto doadora manda no clima: a praia deu uma versão dourada e
quente; o cacto sob o céu azul forte deu uma versão azul e noturna —
a mais perto do original de Van Gogh.

## A Matemática deste projeto

- **Brilho como média.** Cada pixel é uma tupla
  `(vermelho, verde, azul)` com valores de 0 a 255. O brilho dele é
  a média aritmética dos três canais:
  `brilho = (R + G + B) / 3`. Um pixel preto `(0, 0, 0)` tem brilho
  0; um pixel branco `(255, 255, 255)` tem brilho 255.
- **Ordenar por uma chave.** `sorted(pixels, key=brilho)` ordena a
  lista usando uma função como regra de comparação — a mesma ideia de
  ordenar números, aplicada aos pixels pelo brilho deles.
- **Uma bijeção entre dois conjuntos de 160 mil elementos.**
  Ordenando os dois lados pelo mesmo critério, o *k*-ésimo pixel mais
  escuro da minha foto é pareado com o *k*-ésimo lugar mais escuro de
  *A Noite Estrelada*, para todo *k* de 1 a 160 mil. É essa
  correspondência um a um que faz o desenho sobreviver intacto
  enquanto a paleta muda por completo.

## Como rodar

```bash
pip install pillow requests
python starry_night_pixels.py images/cactus.jpg
```

O script baixa *A Noite Estrelada* do Wikimedia Commons (domínio
público), rearranja os pixels da sua foto e salva o resultado ao
lado da foto original. Experimente com qualquer foto colorida:
quanto mais variadas as cores e o brilho, mais rico o resultado.

## O que eu pratiquei

Listas, tuplas, `len()`, índices `[0]` e `[-1]`, funções e
operações — mais uma peça nova, o `sorted` com `key`, o coração do
projeto.
