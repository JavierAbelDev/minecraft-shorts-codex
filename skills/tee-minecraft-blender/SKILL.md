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
