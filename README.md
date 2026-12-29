# CapiHub: landing page

Nova landing page da CapiHub, em um único arquivo.

- `index.html`: página pronta, com CSS, JavaScript e imagens embutidos. Basta abrir no navegador ou hospedar.
- `fonte/page.html`: estrutura, estilos e scripts. **Edite aqui**, não no `index.html`.
- `fonte/build.py`: monta o `index.html` (também guarda os textos dos serviços, clientes e blog).
- `fonte/luz.py`: luzes animadas do hero.
- `fonte/luzes.py` e `fonte/vidro.py`: geram os gradientes (`arco`, `aurora`) e o vidro canelado (`vidro1` a `vidro4`).
- `img/`: imagens e logos usados na página.

## Gerar a página

```sh
python3 fonte/build.py
```

Só é preciso Python 3. Para gerar os gradientes de novo, instale antes `numpy`, `scipy` e `pillow`.

As fontes (Archivo, DM Sans e Inter) vêm do Google Fonts.
