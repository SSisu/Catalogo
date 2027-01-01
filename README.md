# SISU: catálogo de joyería de arcilla polimérica

Catálogo web para ver los pendientes, sin opción de compra. Muestra 10 packs con filtro por categoría (y por color en ordenador), páginas de ocho y una ficha para cada uno, con los consejos de cuidado.

Cada pack de la lista `packs` lleva `precio`, que es el de una unidad (un par). En los packs con varios pares en cada cartón (`cartones` y `porCarton`), el precio es por cartón. `FILTRO_PRECIO=true` enciende el filtro lateral por precio.

Para verlo, abre `index.html` en el navegador.

## Contenido

- `index.html`: la web completa. Los textos de los packs están en la lista `packs`, los de los cuidados en `cuidados`, y los colores y la tipografía, en `:root`.
- `fotos/`: fotos de las fichas. Las dos de portada (`portada.jpg` y `portada-movil.jpg`) ya no se usan.
- `mini/`: miniaturas de la cuadrícula.
- `logo/`: logo original en PNG, y versiones vectoriales del logo completo y del símbolo.
- `estampado.py`: dibuja el estampado de hojas y la sombra de la portada, que están en `logo/`. Ahora no se usan.
- `originales/`: fotos sin retocar.
- `ampliar-fotos.py`: script que amplió las fotos pequeñas para que se vean nítidas al acercar.
- `igualar-fotos.py`: script que igualó la luz y el color de las fotos. Las rutas de los dos scripts son las del entorno donde se hicieron, así que hay que adaptarlas para usarlos en otro sitio.

## Identidad

Eslogan: «Modelada a mano, llevada con alma». Colores, en `:root` de `index.html`:

- Tierra profunda `#3E2419`, fuerza
- Bosque vivo `#788356`, equilibrio
- Arcilla `#C57E58`, calidez
- Flor interior `#C04F6B`, resiliencia
- Luz natural `#F7EFE7`, serenidad. En la web se usa `#F9E9DB`, más cálido, como en la lámina de marca

Los títulos usan Cormorant Garamond, los textos, DM Sans, y los detalles van en mayúsculas espaciadas.

## Estado

Los nombres de los packs y sus descripciones son provisionales.
