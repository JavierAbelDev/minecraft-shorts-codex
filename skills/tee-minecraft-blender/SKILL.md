---
name: tee-minecraft-blender
description: Prepara utilería, personajes y planos de Minecraft en Blender para animar o exportar a Three.js. Úsala para comprobar UV, pivotes, sombras y continuidad.
---

# Prueba del plano

- Trabaja sobre una copia del archivo. Registra versión de Blender, fps, escala por bloque, cámara y recursos del autor. Separa mundo, actores, utilería, luces y cámara en colecciones. Usa una referencia de escala junto a los pies.
- Importa la skin y el rig facilitados. Contrasta cara, espalda y mangas con la referencia. Comprueba el tipo de brazo antes de ajustar los UV. Conserva las capas exteriores separadas. Sitúa los pivotes de hombros, caderas, tapa y bisagras antes de animar.
- Distingue el icono del inventario, la malla en mano y el bloque instalado. En una entrega de objeto, conserva su transformación mundial al cambiar de padre. Comprueba un fotograma antes, el contacto y otro después. El objeto debe existir una sola vez.
- Produce siete pruebas con una cámara común. Guarda gris, color, materiales, luz, juntas, movimiento y cámara final. Usa interpolación Closest en pixel art. Comprueba alpha, caras interiores y bordes de vidrio sobre fondos claros y oscuros. Para un farol usa emisión visible y luz local que alcance los bloques vecinos.
- Anima primero la raíz y después los apoyos. Mide cuánto avanza por ciclo. Bloquea el pie apoyado en coordenadas del mundo. Desplaza la mirada antes de girar el cuerpo y deja tiempo para la reacción.
- Si se entrega GLB, exporta solo la selección necesaria, con UV, texturas permitidas y acciones. Verifica el archivo en una escena vacía y luego en el motor de destino. Compara cámara, orientación, escala, pose y sombras a 360 px. Conserva el .blend editable y capturas del primer cuadro, contacto y salida.

## Reglas de modelado de Tee

Compara al dúo con las referencias autorizadas de G5 a 360 px antes del lote. Conserva la base de 32 px, caras, prendas, accesorios y agarres. Da el mismo nivel de detalle a corredores y secundarios. Comprueba que el encuadre deja comparar sus pistas sin recortar manos ni pies.

En entregas como la del retoño, mira desde la cámara final a mitad del giro. Si la mano lo deja de perfil o el amigo lo tapa, ajusta muñeca o cámara y verifica el inventario tras el corte. En caminos con esquinas, comprueba el apoyo en el vértice y el espacio para la tapa del cofre. Para una estructura del juego registra la plantilla y versión de origen. Identifica por separado las islas y circuitos construidos para un reto.

Consulta [los 32 planos y las medidas de G5](g5/referencias.json) y [las pruebas de producción](g5/pasos.jpg) como referencias. Los tiempos de las dos referencias de personaje son segundos del material de estudio. Sus nombres son identificadores de procedencia. Las imágenes fuente no se distribuyen. Para rodar otro episodio crea su propia ficha.

Fija un fotograma y la misma cámara para los primeros seis pases. Repite cada control en entornos, edificios, personajes, vehículos, objetos y efectos según el plano. Registra evidencia y pendientes antes del render final. El proceso queda en la ficha interna.

| Pase | Condición para avanzar |
|---|---|
| 1 · Modelo gris | A escala real de escena, comprueba grosor, proporciones, silueta, apoyos y uniones. Separa primer plano, acción y fondo. |
| 2 · Color | Con colores planos reduce a 360 px. Identifica al protagonista y el verbo de la acción sin sonido. |
| 3 · Materiales | Comprueba orientación UV, veta, tamaño del píxel, relieve, rugosidad y reflejos según el uso de cada pieza. |
| 4 · Luz | Aísla ambiente, principal y emisión. Los pies y manos proyectan contacto sin huecos. Comprueba dirección, dureza y longitud de las sombras respecto al tamaño y distancia de la fuente. Revisa en movimiento que no parpadeen. Conserva detalle en luces y negros. |
| 5 · Superficies | Revisa juntas, remates, desgaste, depósitos, zonas protegidas e intersecciones. Justifica cada detalle en cámara. |
| 6 · Movimiento | Ensaya acción, entorno y efectos por separado. Comprueba peso, ritmo, continuidad, apoyos y cambio de mano a 1×. |
| 7 · Cámara | Ajusta focal, profundidad de campo, encuadre y recorrido. Repite la lectura a 360 px. Corrige y vuelve a comparar. |

En inventario comprueba el icono. En mano verifica transformación y agarre. En mundo usa el modelo colocado con su estado real. Distingue farol colgado y apoyado. Compara luz encendida y apagada desde el mismo punto y verifica el efecto en caras vecinas. Si falta una textura registra origen y pieza pendiente. Nunca improvises una textura ni sustituyas la pieza final por un cubo plano.

### Reconstruir la utilería G5

![Prueba de Blender](g5/Blender_G5.png)

Desde la raíz, instala los packs con la skill Studio y ejecuta Blender 4.5 en un proceso aparte. Si Blender no está en PATH usa la ruta del ejecutable.

```sh
python skills/tee-minecraft-studio/scripts/recursos.py
blender --background --factory-startup --python-exit-code 1 --python skills/tee-minecraft-blender/g5/modelos.py -- packs
```

El [generador](g5/modelos.py) prepara salida-g5/Utileria_G5.blend y salida-g5/assets/utileria.json. Añade --render después de packs para obtener la prueba de iluminación. Usa una carpeta nueva al repetir. El JSON de geometría contiene pico, cubeta, agua, farol y cadena. El archivo Blender añade muestras de vidrio y obsidiana. Conserva localmente el archivo con recursos empaquetados.

Comprueba las dimensiones en metros antes de aplicar transformaciones de escena. El catálogo usa Y vertical. Convierte (x,y,z) a (x,-z,y) en Blender. Comprueba los triángulos, vértices por UV y texturas contra el catálogo. Los ángulos de cámara de las fichas están en grados. Para reproducir el encuadre usa la misma relación 9:16 y el mismo campo de visión vertical.
