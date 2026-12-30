[![Minecraft Shorts con Codex · De la idea al plano final](media/portada.jpg)](#tráiler)

<p align="center">
  <a href="#instalar-en-codex"><b>Instalar las 4 skills</b></a>　•　
  <a href="#tráiler">Ver el tráiler</a>　•　
  <a href="https://www.youtube.com/@Nexus_play77-r4q">YouTube</a>　•　
  <a href="skills/tee-minecraft-studio/SKILL.md">Leer la guía</a>
</p>

**¿Qué casa aguanta la explosión, la de madera o la de obsidiana?** Mira el [anuncio de 48 segundos](#tráiler) y prueba el mismo proceso con tu propia historia. Aquí tienes las cuatro skills que guían a Codex desde la primera línea del guion hasta el MP4 con voz y subtítulos.

## Instalar en Codex

Pega esta petición en Codex y reinicia la sesión tras instalar.

```text
$skill-installer instala desde JavierAbelDev/minecraft-shorts-codex las cuatro carpetas
skills/tee-minecraft-studio
skills/tee-minecraft-guion
skills/tee-minecraft-blender
skills/tee-minecraft-montaje
```

También puedes copiar las cuatro carpetas de `skills/` a `.agents/skills/` de tu proyecto. Conserva cualquier versión personalizada que ya tengas.

| Skill | Entrega |
|---|---|
| [Studio](skills/tee-minecraft-studio/SKILL.md) | Coordina el corto, revisa planos y prepara portada y descripción |
| [Guion](skills/tee-minecraft-guion/SKILL.md) | Locución, storyboard y tiempos |
| [Blender](skills/tee-minecraft-blender/SKILL.md) | Utilería, actuación y pruebas de cámara |
| [Montaje](skills/tee-minecraft-montaje/SKILL.md) | Mezcla, subtítulos y MP4 |

## Primer encargo

```text
$tee-minecraft-studio Haz un corto de 50 segundos. Cada vez que apago
el farol aparece un peldaño. Usa mi personaje y los recursos de assets/.
Primero entrega la locución y dos pruebas desde la misma cámara,
con el farol encendido y apagado. Si falta algo, indica qué archivo.
```

Para probar la planificación desde la raíz del repositorio basta Python 3.9 o posterior.

```sh
python skills/tee-minecraft-studio/scripts/planos.py skills/tee-minecraft-studio/ejemplo.json
```

El comando imprime los intervalos en fotogramas y detecta huecos o solapamientos. Para producir vídeo necesitas un proyecto 3D compatible, recursos autorizados, locución y FFmpeg. La skill aporta instrucciones y herramientas de planificación. El motor, la skin de Tee, las voces y los paquetes de texturas se obtienen por separado.

Proyecto independiente de Javier Abel. Sin afiliación con Mojang ni Microsoft.

## Curiosidades con Tee y su amigo

Las guías incorporan tres casos de producción. La carrera sobre nieve enseña a presentar las pistas, los cuadros a reservar la revelación y Skyblock a mantener la continuidad de objetos y movimientos. El perfil de voz se comprueba con una frase antes de producir el resto. Las referencias privadas permanecen en tu proyecto.

Para revisar tu propio máster de 1440 × 2560 a 60 fps, usa el plan definitivo con el formato de [ejemplo.json](skills/tee-minecraft-studio/ejemplo.json). Ejecuta desde la raíz con Python 3.9+, FFmpeg 5.1+ y ffprobe.

```sh
python skills/tee-minecraft-studio/scripts/revisar.py final.mp4 --muestras planos.json control --riesgo 406 --riesgo 2200
```

Elige tus fotogramas de riesgo contando desde cero. El programa crea una carpeta nueva con capturas a 360 px del inicio, mitad y final de cada plano y los instantes extra. `control/indice.json` vincula cada PNG con su fotograma, tiempo y marcas. Si coinciden dos marcas, comparten imagen. Comprueba también el audio y el bucle a velocidad normal.

## Tres planos, tres decisiones

| G2 · La antorcha y la netherita | G3 · Un millón de diamantes | G5 · Tres diamantes y una pared de vidrio |
|:---:|:---:|:---:|
| [![Tee bajo luz cálida](media/g2.jpg)](media/g2.mp4) | [![Tee frente al cofre](media/g3.jpg)](media/g3.mp4) | [![Tee compara dos bloques](media/g5.jpg)](media/g5.mp4) |
| [Ver la reacción](media/g2.mp4) | [Ver la profundidad](media/g3.mp4) | [Ver la elección](media/g5.mp4) |

Pulsa una imagen para abrir su MP4. Son extractos de ocho segundos sin audio. Si GitHub solo muestra el archivo, pulsa **Download raw file**.

En G5, el vidrio deja ver la cara de Tee mientras el bloque oscuro tapa parte del encuadre. Esa diferencia cuenta la decisión incluso con el sonido apagado. El corto completo tiene 32 planos en 50,85 segundos. Usé Blender para la utilería, Three.js para la escena y Kokoro para la voz.

## Recursos de G5

Desde la raíz del proyecto descargado, ejecuta con Python 3.9+ o pide a Codex que lo haga. Requiere Internet la primera vez.

```sh
python skills/tee-minecraft-studio/scripts/recursos.py
```

Se instalan 6.067 archivos de [Classique de truyty](https://mediafilez.forgecdn.net/files/10362/961/texture-pack-classique-26.4-and-below.zip) y [Weskerson’s 3D Items](https://modrinth.com/resourcepack/tools-and-utils) en `packs/`. Cada ZIP se comprueba con SHA-512 antes de extraer. Una segunda ejecución verifica los archivos locales. Conserva los créditos y consulta las condiciones de los autores antes de publicar. Los paquetes quedan fuera de Git.

Si ya tienes ambos ZIP originales, añade `--offline offline` al comando y colócalos en la carpeta `offline/` con estos nombres.

- `texture-pack-classique-26.4-and-below.zip`
- `Weskerson's 3D Items.zip`

Para comprobar el máster ejecuta `python skills/tee-minecraft-studio/scripts/revisar.py final.mp4`. Requiere FFmpeg y ffprobe. Para los extractos de esta galería añade `--clip`.


## Dentro del taller de G5

[![Utilería de G5 en Blender](skills/tee-minecraft-blender/g5/Blender_G5.png)](skills/tee-minecraft-blender/SKILL.md)

[Reglas y reconstrucción en Blender](skills/tee-minecraft-blender/SKILL.md) · [Metadatos de los 32 planos](skills/tee-minecraft-blender/g5/referencias.json) · [Comparación de pases](skills/tee-minecraft-blender/g5/pasos.jpg)

El generador reconstruye la utilería con los paquetes instalados localmente. El catálogo incluye medidas de cinco mallas, referencias de UV, posición de cámara, objetivo y campo de visión. El personaje del canal y la escena completa se muestran como referencia visual.

## Tráiler

[![Reproducir el tráiler de Minecraft Shorts con Codex](media/trailer.jpg)](https://github.com/JavierAbelDev/minecraft-shorts-codex/raw/refs/heads/main/media/promo.mp4)

**[Ver o descargar el MP4](https://github.com/JavierAbelDev/minecraft-shorts-codex/raw/refs/heads/main/media/promo.mp4)** · 48 segundos · Locución sintética en español y subtítulos

El roble viene de la plaza de aldea (`plains_meeting_point_3.nbt`) y la casa de `plains_small_house_3.nbt`. Para el búnker reutilicé la estructura de la casa con bloques de obsidiana. Las texturas del entorno vienen del paquete Classique.

Una casa de madera, un búnker de obsidiana y una prueba que se sale de control. El anuncio tiene animación 3D original y una recreación de la interfaz de Codex. Los tres clips de la galería son ejemplos independientes.

[Instalar en Codex](#instalar-en-codex) · [Más historias de Tee](https://www.youtube.com/@Nexus_play77-r4q) · [Javier Abel](https://github.com/JavierAbelDev)
