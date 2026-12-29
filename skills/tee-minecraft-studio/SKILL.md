---
name: tee-minecraft-studio
description: Crea y revisa cortos verticales 3D de Minecraft con Codex. Úsala para guiones en español latino, planos de Tee, utilería, animación, sincronía con voz, subtítulos y montaje MP4.
---

# Dirección de cortos

Lee ESTADO.md del proyecto si existe. Reanuda el primer plano pendiente. Registra versión, fuentes, pruebas, decisiones y siguiente paso al cerrar. Si solo se pide guion o revisión, respeta ese alcance.

## Historia y tiempos

- Escribe en primera persona y español latino natural. Abre con una decisión visible. Presenta una regla, deja que el protagonista la pruebe, muestra el costo y termina con una consecuencia que dé otro sentido al inicio. Distingue ficción de mecánicas comprobadas.
- Trabaja en 9:16, de 45 a 115 s. Separa la locución limpia de indicaciones técnicas. Conserva las frases aprobadas. Fija la toma definitiva antes de ajustar cortes y gestos. Usa la voz aportada o un sintetizador autorizado. Comprueba presupuesto antes de gastar.
- Divide cada acción por intención, mirada y respuesta. Usa ejemplo.json como esquema y ejecuta scripts/planos.py sobre el plan. Los tiempos son segundos absolutos. Si una palabra en w del intervalo [a,b] pasa a [t,n], estima t+(w-a)*(n-t)/(b-a) para b>a y corrige escuchando.
- Guarda una ficha por plano con intervalo, frase, estado inicial y final, posición, mano, objeto, cámara, fuente, PNG real, pruebas y pendientes. Mantén un único mapa del mundo y un inventario entre cortes.

## Preparación y siete pases

Localiza la skin y el rig autorizados. Si se pide Tee, usa el modelo canónico aportado. Cataloga recursos por nombre, ruta relativa, UV y uso en inventario, mano o mundo. Da preferencia a Classique de truyty si el usuario lo aporta. Respeta el orden y duración de los cuadros de textura y usa filtrado nearest. Si falta una pieza, identifica la fuente pendiente y continúa con los planos independientes. Evita sustitutos de color o texturas inventadas.

Aplica los pases a personajes, escenario, objetos y efectos. Guarda capturas comparables desde la misma cámara antes de cambiar el encuadre.

1. En gris comprueba silueta, grosor, escala, uniones, apoyos y tres niveles de profundidad.
2. Con colores planos reduce a 360 px de ancho. Deben distinguirse protagonista, acción y objeto.
3. Revisa orientación de caras, UV, veta, relieve, rugosidad y reflejos. En vidrio comprueba el orden de transparencias.
4. Separa ambiente, luz principal y emisión. Compara faroles apagados y encendidos. Revisa luz sobre el suelo, sombra proyectada y contactos en movimiento.
5. Añade juntas y desgaste donde procedan. Evita que dedos, herramientas o ropa atraviesen mallas.
6. Prueba acción, ambiente y partículas por separado. Ancla el pie durante el apoyo, desplaza la raíz según la zancada y sincroniza brazos y peso. Comprueba que el personaje rebasa marcas fijas.
7. Ajusta focal y recorrido con claves de cámara. Mantén eje y mirada. Revisa el inicio, contacto y salida de cada corte a velocidad real.

## Producción y control

Usa Blender para piezas que requieran modelado específico y exporta GLB con pivotes y escala comprobados. Integra las mallas en Three.js. Conserva el motor del proyecto. Como referencia opcional consulta [McShort](https://github.com/fahniazz/shorts-studio-skills/tree/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/engines/minecraft). En Remotion con McShort usa useMcFrame para el tiempo global. Si la lógica está a 30 fps, convierte por segundos al renderizar a 60. Evita reiniciar el reloj en cada corte.

Prueba primero una acción a 360 px y después el borrador a 1080×1920 y 30 fps. Verifica las fichas y capturas antes de montar. Para el máster renderiza la escena a 1440×2560 y 60 fps. Agrupa planos completos en tramos cercanos a 1200 cuadros. Reutiliza solo si coinciden versión, entradas y recuento. Rehaz el tramo afectado cuando cambie la escena aunque dure lo mismo.

Alinea efectos a los contactos. Mantén la voz inteligible. Integra subtítulos ASS de dos o tres palabras por grupo, con contraste, sin tapar cara, manos ni controles móviles. Monta H.264 y AAC con FFmpeg. Comprueba duración, fps y pistas con ffprobe y decodifica con:

```sh
ffmpeg -v error -xerror -i final.mp4 -f null -
```

Reproduce a 1× y 360 px. Revisa sincronía, primer y último cuadro, silencios, parpadeos y cortes. Entrega MP4, locución limpia, subtítulos, fichas y estado. Indica las pruebas omitidas.

## Archivos incluidos y continuidad

Resuelve scripts/ y ejemplo.json respecto a este SKILL.md. Ejecuta desde el directorio del vídeo. Usa Python 3.9+. En encargos de producción que usen los recursos de G5, ejecuta scripts/recursos.py antes del storyboard. Si existe offline/ con ambos ZIP, añade --offline offline. Si el proyecto ya tiene un catálogo válido, reutilízalo. El instalador guarda un índice de integridad en cada packs/<nombre>/index.json. Es un inventario de archivos. Construye el mapa de materiales del motor por separado.

- Lee packs/classique/assets/minecraft/textures/ y conserva los .png.mcmeta. Anima cada secuencia con su duración en ticks a 20 ticks/s. Respeta cuadros explícitos, repeticiones y tiempos individuales. Para Weskerson resuelve identificadores de modelo desde assets/<namespace>/models y sus referencias parent y textures. Usa los pivotes de display según mano o inventario. Comprueba las rutas reales del índice antes de cargar.
- En el storyboard registra cada frase como sujeto, verbo, objeto, segundo y evidencia visible. Usa esta ficha por corte.

| Plano e intervalo | Voz y acción | Entrada → salida | Cámara y foco | Recursos y PNG | Revisado / pendiente |
|---|---|---|---|---|---|
| 01 · 0–2 s | Apagué el farol. Baja la mano. | Luz activa → primer peldaño | Perfil fijo, foco en el pie | Anotar modelo y captura | Comparar las dos luces |

- Ejecuta scripts/revisar.py sobre el máster. Con --clip solo exige vídeo H.264 vertical decodificable. Guarda el resultado junto a la revisión visual.
- Acredita Classique de truyty y [Weskerson’s 3D Items](https://modrinth.com/resourcepack/tools-and-utils). Mantén los recursos descargados fuera del repositorio. No publiques ZIP, claves ni voces privadas.

## Skills complementarias

Si están instaladas, usa $tee-minecraft-guion para historia y storyboard, $tee-minecraft-blender para mallas y actuación y $tee-minecraft-montaje para voz, subtítulos y exportación. Comparte planos.json, la toma aprobada y ESTADO.md entre etapas. Si solo se instaló esta carpeta, sigue el flujo anterior.
