# APP Metas — Front-end

Interface web para gerenciamento de metas, desenvolvida com HTML, CSS e JavaScript puro (vanilla JS). Consome a API REST do projeto [app_metas_back_end](../app_metas_back_end/README.md).

---

## Funcionalidades

- **Cadastro de metas** — formulário para criação de novas metas com código, descrição, critério de aceite, observação, prazo, status e ano.
- **Listagem de metas** — tabela com todas as metas cadastradas, carregadas automaticamente ao abrir a página.
- **Edição de metas** — ao clicar em uma linha da tabela, o formulário de alteração é preenchido automaticamente; ao confirmar, a linha é atualizada em tela e no banco.
- **Exclusão de metas** — botão "×" em cada linha com confirmação antes da remoção.

---

## Estrutura de arquivos

```
app_metas_front_end/
├── index.html      # Estrutura da página (formulários e tabela)
├── scripts.js      # Lógica de comunicação com a API e manipulação do DOM
├── styles.css      # Estilos da interface
└── img/
    └── img01.png   # Banner do cabeçalho
```

---

## Como executar

Este é um front-end estático — não requer instalação de dependências ou build.

1. Certifique-se de que o back-end esteja em execução em `http://127.0.0.1:5000`  
   (veja as instruções em [app_metas_back_end](../app_metas_back_end/README.md)).

2. Abra o arquivo `index.html` diretamente no navegador 

---

## Integração com a API

A URL base da API está definida diretamente nas funções de `scripts.js`:

```
http://127.0.0.1:5000
```

Para apontar para outro endereço (ex.: servidor de produção), altere as constantes `url` nas funções `getListMetas`, `postMeta`, `updateMeta` e `deleteMeta`.

| Operação      | Método HTTP | Endpoint       |
|---------------|-------------|----------------|
| Listar metas  | `GET`       | `/metas`       |
| Criar meta    | `POST`      | `/meta`        |
| Alterar meta  | `PUT`       | `/meta`        |
| Excluir meta  | `DELETE`    | `/meta?codigo=`|

---

## Requisitos

- Navegador moderno com suporte a ES6+ (Chrome, Edge, Firefox, Safari).
- Back-end `app_metas_back_end` em execução e acessível.

