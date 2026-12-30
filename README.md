# Ronaldo Home

Casa térrea em L, sem laje, em um lote plano de 20 × 24 m. **Estudo preliminar 06**: todas as medidas são propostas até serem conferidas.

**Ver a casa em 3D:** https://isousax.github.io/ronaldo-home/

- `index.html`, `model.json`, `lib/`: a página 3D (casa, passeio por dentro, fases da obra, cores e caderno)
- `caderno-ronaldo-home.pdf`: 45 páginas A3: planta, estrutura, economia, água, esgoto, quadro de luz, ar, sol e vento, materiais e fases
- `planta-ronaldo-home.dxf`: planta, estrutura, canos e energia em milímetros, cada um na sua camada
- `fonte/`: os programas que geram tudo. A planta fica em `planta_b2.py` e `planta_b3.py`, e a estrutura e as instalações em `projeto.py`. O resto sai deles

Ordem para refazer: `modelo3d.py site/model.json`, `mkfases.py`, `paginas.py`, `montar.py`, `fotos.mjs`, `dxf.py`, `caderno.py` (que chama `caderno2.py`), `pdf.mjs`.
`modelo3d.py` e `montar.py` usam como base a página do repositório `isousax/my-home`.

As contas de estrutura e instalações são pré-dimensionamento, com solo estimado em 1,0 kgf/cm². O responsável confere antes de executar.
