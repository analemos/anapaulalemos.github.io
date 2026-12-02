# Site de Ana Paula Lemos — publicação no GitHub Pages

Site-portfólio estático de produto: `index.html` + uma página por case em `cases/`, com estilo compartilhado em `assets/style.css`. Não precisa de build. Funciona em qualquer hospedagem estática; aqui o passo a passo é para o **GitHub Pages**.

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `index.html` | Página inicial: destaques, cases, processo, trajetória, competências, sobre e contato |
| `cases/*.html` | Uma página por case (tarifação, categorização, APIs de dados, PARALELOS) |
| `assets/style.css` | Estilo compartilhado (tema claro e escuro) |
| `CV.pdf` | Currículo baixado pelos botões "Currículo" |
| `resumo.html` | Atalho: `seusite/resumo.html` abre direto o PDF |
| `favicon.svg` | Ícone da aba (monograma TK) |
| `.nojekyll` | Diz ao GitHub para servir os arquivos como estão |
| `foto.jpg` | Foto de perfil (640×640), usada no cartão do topo |

---

## Passo a passo — pelo navegador (sem instalar nada)

1. **Crie a conta** em <https://github.com> (se ainda não tiver). Escolha o nome de usuário com cuidado: ele vira o endereço do site. Usuário da Ana Paula: `anapaulalemos` → site `https://anapaulalemos.github.io`.
2. **Crie o repositório**: clique em **+ → New repository**.
   - *Repository name*: exatamente `anapaulalemos.github.io` (`anapaulalemos.github.io`).
   - Marque **Public**.
   - Clique em **Create repository**.
3. **Envie os arquivos**: na página do repositório, clique em **uploading an existing file** (ou **Add file → Upload files**).
   - Descompacte o .zip e arraste `index.html`, `CV.pdf`, `resumo.html`, `favicon.svg` e `foto.jpg` e as pastas `cases`, `assets` e `fonte` (o GitHub aceita arrastar pastas inteiras).
   - O arquivo `.nojekyll` começa com ponto e o Windows pode escondê-lo. Se não aparecer, crie-o pelo GitHub: **Add file → Create new file**, nome `.nojekyll`, conteúdo vazio, **Commit**.
   - Em *Commit changes*, escreva "Primeira versão do site" e clique **Commit changes**.
4. **Ative o Pages**: **Settings → Pages**.
   - *Source*: **Deploy from a branch**.
   - *Branch*: **main** e pasta **/ (root)** → **Save**.
5. **Aguarde 1–3 minutos** e abra `https://anapaulalemos.github.io`. O andamento aparece na aba **Actions** (ícone verde = publicado).

## Passo a passo — pelo terminal (Git)

Pré-requisito: Git instalado (<https://git-scm.com/download/win>).

```bash
# 1. crie antes o repositório anapaulalemos.github.io no GitHub (passo 2 acima), vazio
# 2. na pasta onde estão os arquivos do site:
cd caminho/para/site
git init
git add .
git commit -m "Primeira versão do site"
git branch -M main
git remote add origin https://github.com/anapaulalemos/anapaulalemos.github.io.git
git push -u origin main
```

Depois faça o passo 4 (Settings → Pages) uma única vez.

### Para atualizar depois

Pelo navegador: abra o arquivo no GitHub → ícone de lápis (editar) ou **Add file → Upload files** para substituir (mesmo nome) → **Commit changes**.

Pelo terminal:

```bash
git add .
git commit -m "Atualiza currículo"
git push
```

O site é republicado sozinho em 1–3 minutos. Se o navegador mostrar a versão antiga, use **Ctrl + F5**.

---

## Personalizações rápidas no `index.html`

- **LinkedIn**: já configurado (`linkedin.com/in/ana-paula-silva-lemos`). Para trocar, edite `LINKEDIN` no início de `fonte/gerar_site.py` e rode o script, ou substitua o endereço nos arquivos HTML.
- **Foto**: para trocar, substitua `foto.jpg` (quadrada, ~640×640 px) mantendo o mesmo nome.
- **Endereço do site**: configurado para `https://anapaulalemos.github.io/` (tag `og:url` e topo do `CV.pdf`).
- **Novo case**: adicione um item na lista `CASES` de `fonte/gerar_site.py` (contexto, desafio, papel, decisões, resultado) e rode `python3 fonte/gerar_site.py .`
- **Novo currículo**: substitua `CV.pdf` por um arquivo com o mesmo nome.

## Domínio próprio (opcional)

Em **Settings → Pages → Custom domain**, informe o domínio (ex.: `anapaulalemos.com.br`) e, no seu provedor de DNS, crie um registro `CNAME` apontando `www` para `anapaulalemos.github.io`. Marque **Enforce HTTPS** quando liberar.

## Pasta `fonte/` (para atualizar o currículo)

- `fonte/cv.html` — código-fonte do currículo (layout A4 de 2 páginas). Edite o texto aqui.
- `fonte/gerar_pdf.js` — gera o `CV.pdf` com Playwright/Chromium: `node fonte/gerar_pdf.js "$PWD/fonte/cv.html" CV.pdf`
- `fonte/gerar_site.py` — gera `index.html` e as páginas de case a partir dos textos no próprio script: `python3 fonte/gerar_site.py .`
- `fonte/gerar_docx.py` — gera a versão .docx (compatível com ATS/Gupy) a partir do `cv.html`; requer pandoc.

A skill **CV Ana Paula** usa estes arquivos como ponto de partida nas próximas atualizações.
