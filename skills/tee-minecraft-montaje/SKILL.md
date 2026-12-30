---
name: tee-minecraft-montaje
description: Sincroniza voz, efectos y subtítulos en cortos de Minecraft con FFmpeg. Úsala para montar MP4, revisar el audio y validar una entrega vertical.
---

# Montaje desde la toma aprobada

En la serie de Tee, respeta el perfil autorizado del proyecto. Si está configurado César de Coloso Nocturno, compara una frase contra su referencia antes de continuar. Revisa nombres, sibilantes, primera y última palabra, y palabras añadidas. Conserva las tomas buenas. Al reemplazar una frase ajusta los tiempos posteriores afectados y vuelve a escuchar las uniones. Informa si la voz es una aproximación local.

1. Inspecciona cada entrada con ffprobe. Registra fps, duración, dimensiones, canales y frecuencia de muestreo. Confirma que vídeo y voz parten del mismo origen temporal. Conserva los originales.
2. Usa las palabras de la toma definitiva como reloj. Coloca cada ataque de sonido en el cuadro de contacto. Mezcla la voz al centro, reduce ambiente bajo las frases y revisa los picos con volumedetect. Evita recortes, silencios involuntarios y cambios de nivel entre tomas.
3. Prepara subtitulos.ass en la resolución real. Agrupa dos o tres palabras, respeta pausas y nombres propios, comprueba acentos y contraste. Evita que el texto cubra el objeto de la acción. Confirma que FFmpeg dispone del filtro subtitles y de la fuente usada.
4. Con imagen.mp4 ya renderizado, mezcla.wav completa y ambos de igual duración, ejecuta desde su carpeta. El comando conserva los fps del vídeo y evita sobrescribir archivos.

```sh
ffmpeg -n -i imagen.mp4 -i mezcla.wav -map 0:v:0 -map 1:a:0 -vf "subtitles=subtitulos.ass" -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -ar 48000 -b:a 192k -movflags +faststart final.mp4
ffmpeg -n -i final.mp4 -vf scale=360:640 -c:v libx264 -crf 23 -c:a copy movil.mp4
ffmpeg -v error -xerror -i final.mp4 -f null -
```

5. Reproduce movil.mp4 a velocidad normal. Verifica legibilidad, ritmo, contactos y última sílaba. Si está instalada la skill principal ejecuta scripts/revisar.py sobre final.mp4. Entrega la versión final, el ASS editable y una lista breve de incidencias.

Conserva la copia móvil solo como prueba interna. Comprueba también el máster con audio a 1×, incluida la transición del último cuadro al primero. Para inspeccionar cortes añade `--muestras planos.json control` a la revisión del máster. Registra por toma los defectos observados y la prueba que permitiría detectarlos antes del siguiente render.
