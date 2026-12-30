# Ronaldo Home

Casa térrea em L, sem laje, em um lote plano de 20 × 24 m. **Estudo preliminar 04**: todas as medidas são propostas até serem conferidas.

**Ver a casa em 3D:** https://isousax.github.io/ronaldo-home/

- `index.html`, `model.json`, `lib/`: a página 3D (casa, passeio por dentro, fases da obra, cores e caderno)
- `caderno-ronaldo-home.pdf`: planta, telhado, medidas e etapas
- `planta-ronaldo-home.dxf`: planta em milímetros
- `fonte/`: os programas que geram tudo. A planta fica em `planta_b2.py` e `planta_b3.py`, e o resto sai dela

Ordem para refazer: `mkfases.py`, `modelo3d.py site/model.json`, `montar.py`, `dxf.py`, `caderno.py`, `pdf.mjs`.
`modelo3d.py` e `montar.py` usam como base a página do repositório `isousax/my-home`.

Estrutura, água, esgoto e energia ainda não foram calculados.
