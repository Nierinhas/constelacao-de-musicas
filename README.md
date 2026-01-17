# Constelação de Músicas 🎵✨

Projeto em Python para cadastrar e organizar músicas em uma “constelação” pessoal, registrando **título**, **artista**, **emoção** e **fase da vida**.
Os dados podem ser **salvos e carregados** em arquivo **JSON**.

## Funcionalidades

* Cadastrar músicas
* Listar músicas cadastradas
* Buscar músicas por:

  * artista
  * emoção
  * fase da vida
* Salvar em `musicas.json`
* Carregar de `musicas.json`

## Como executar

1. Tenha o Python 3 instalado
2. No terminal, entre na pasta do projeto
3. Rode:

```bash
python main.py
```

## Estrutura do projeto

* `main.py` → menu e fluxo principal
* `musicas.py` → funções de cadastro/listagem/buscas
* `arquivo.py` → salvar/carregar em JSON
* `musicas.json` → arquivo gerado com os dados (aparece após salvar)

## Próximas melhorias (ideias)

* Melhorar buscas ignorando maiúsculas/minúsculas
* Edição/remoção de músicas
* Separar por categorias / favoritos
