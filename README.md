# Ronaldo Home

Casa térrea em L, sem laje, em um lote plano de 20 × 24 m. **Estudo preliminar 08**: todas as medidas são propostas até serem conferidas.

**Ver a casa em 3D:** https://isousax.github.io/ronaldo-home/

**Vídeo da casa, com narração:** https://isousax.github.io/ronaldo-home/#video

- `index.html`, `model.json`, `lib/`: a página 3D (casa, passeio por dentro, fases da obra, cores e caderno)
- `voz/`: a narração do vídeo, um arquivo por cena
- `caderno-ronaldo-home.pdf`: 47 páginas A3: planta, estrutura, economia, água, esgoto, quadro de luz, ar, sol e vento, materiais, custo de cada fase e como parar a obra
- `planta-ronaldo-home.dxf`: planta, estrutura, canos e energia em milímetros, cada um na sua camada
- `fonte/`: os programas que geram tudo. A planta fica em `planta_b2.py` e `planta_b3.py`, e a estrutura e as instalações em `projeto.py`. O resto sai deles

Ordem para refazer: `modelo3d.py site/model.json`, `w/mkfases.py`, `paginas.py`, `montar.py`, `video.py site` (vídeo, em `fonte/video/`; as gravações de `voz/` vão em `fonte/video/mp3/`), `fotos.mjs`, `dxf.py`, `caderno.py` (que chama `caderno2.py` e `caderno3.py`), `pdf.mjs`.
Tudo o que é preciso para refazer está em `fonte/`: rodar de dentro dela, com uma cópia do site em `fonte/site/`. Antes, `projeto.py` confere canos, pilares e fios.

As contas de estrutura e instalações são pré-dimensionamento, com solo estimado em 1,0 kgf/cm². O responsável confere antes de executar.
