# Imports Martins — Site Institucional

Landing page da **Imports Martins**, importadora de motos elétricas — Filial Vitória da Conquista, Bahia. Representante oficial da marca **Veloster** no Brasil.

## Estrutura

| Arquivo | Descrição |
|---|---|
| `index.html` | **Build final** — arquivo único autocontido (CSS, JS e imagens embutidos). Abre direto em qualquer navegador, sem servidor. |
| `index.src.html` | Fonte do HTML com caminhos de assets separados — edite este. |
| `assets/css/style.css` | Estilos (tema preto/dourado, responsivo). |
| `assets/js/main.js` | Menu mobile e utilidades. |
| `assets/img/` | Imagens do site (cards, hero, fundos). |
| `build.py` | Gera `index.html` a partir de `index.src.html` embutindo CSS/JS/imagens. |

## Desktop e Mobile

O site é **responsivo** — o mesmo `index.html` serve desktop e mobile:

- **Desktop** (>960px): grid de 3 colunas, nav de vidro completa.
- **Mobile** (≤960px): coluna única, menu hambúrguer, botões em largura total.

## Como editar

1. Edite `index.src.html`, `assets/css/style.css` ou `assets/js/main.js`.
2. Rode o build:

```bash
python3 build.py
```

3. O `index.html` final é regenerado com tudo embutido.

## Publicação (GitHub Pages)

Em **Settings → Pages**, selecione a branch `main` e a pasta `/ (root)`. O site fica disponível em `https://<usuario>.github.io/<repo>/`.

## Seções

- **Hero** — chamada principal com CTA de WhatsApp
- **Modelos** — Vitra, Triciclo e Tank com consulta via WhatsApp
- **Marca** — seção institucional Veloster
- **Lojistas** — proposta B2B para revendedores
- **Contato** — WhatsApp Vendas, SAC e Instagram

## Contato

- WhatsApp Vendas: (21) 99890-6387
- SAC: (21) 96724-9246
- Instagram: [@_importsmartins](https://www.instagram.com/_importsmartins/)
