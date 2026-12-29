# Minecraft Shorts con Codex

**De una idea a un corto vertical de Tee.** Esta skill guía a Codex para escribir la historia, planear los cortes, animar en 3D y revisar el montaje en pantalla pequeña.

[YouTube · Nexus_play77](https://www.youtube.com/@Nexus_play77-r4q) · [Javier Abel](https://github.com/JavierAbelDev) · [Leer la skill](skills/tee-minecraft-studio/SKILL.md)

## Tres planos, tres decisiones

| G2 · La antorcha y la netherita | G3 · Un millón de diamantes | G5 · Tres diamantes y una pared de vidrio |
|:---:|:---:|:---:|
| [![Tee bajo luz cálida](media/g2.jpg)](media/g2.mp4) | [![Tee frente al cofre](media/g3.jpg)](media/g3.mp4) | [![Tee compara dos bloques](media/g5.jpg)](media/g5.mp4) |
| [Ver la reacción](media/g2.mp4) | [Ver la profundidad](media/g3.mp4) | [Ver la elección](media/g5.mp4) |

Pulsa una imagen para abrir su MP4. Son extractos de ocho segundos sin audio. Si GitHub solo muestra el archivo, pulsa **Download raw file**.

En G5, el vidrio deja ver la cara de Tee mientras el bloque oscuro tapa parte del encuadre. Esa diferencia cuenta la decisión incluso con el sonido apagado. El corto completo tiene 32 planos en 50,85 segundos. Usé Blender para la utilería, Three.js para la escena y Kokoro para la voz.

## Instalar en Codex

Pega esta petición en Codex y reinicia la sesión tras instalar.

```text
$skill-installer instala https://github.com/JavierAbelDev/minecraft-shorts-codex/tree/main/skills/tee-minecraft-studio
```

También puedes copiar la carpeta completa `skills/tee-minecraft-studio` a `.agents/skills/` de tu proyecto. Conserva cualquier versión personalizada que ya tengas.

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
