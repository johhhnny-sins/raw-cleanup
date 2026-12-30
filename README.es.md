# RAW Cleanup: encuentra los RAW sin JPG, aunque el JPG tenga otro nombre

![Un carrete de película delante de las palabras RAW Cleanup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · **Español** · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

RAW Cleanup encuentra los archivos RAW que nunca exportaste a JPG y los mueve a una carpeta aparte, para que los revises y liberes espacio. Relaciona las fotos por cámara y hora de captura, así que también funciona si Lightroom cambió el nombre de los JPG. Nunca borra nada.

<p align="center">
<a href="../../releases/latest/download/RawCleanup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-5B3FA8?style=for-the-badge&logoColor=white" alt="Descargar para Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Deja una propina" height="46"></a>
</p>

**Por qué esta**

- **Encuentra fotos renombradas**: compara la cámara y la hora de captura, no solo el nombre
- **Prudente**: si no está segura, conserva el RAW
- **Gratis y con deshacer**: los archivos se mueven, nunca se borran, y un comando los devuelve

> [!NOTE]
> **Versión inicial (0.1).** Revisa los archivos movidos antes de borrarlos. Un RAW sin JPG puede ser una foto que todavía quieres.

![Demostración: RAW Cleanup](images/demo.gif)

## Qué se ha probado

| Configuración | Resultado |
| --- | --- |
| Un evento, 832 archivos NEF de Nikon y 288 JPG con otro nombre | La simulación encontró 285 exportados y 547 sin exportar (16,6 GB) |
| Mover y deshacer con copias de 21 NEF del mismo evento | 15 movidos con sus archivos XMP; después, todos volvieron idénticos |
| CR2, CR3, ARW, DNG, RW2, RAF, ORF y otros formatos | Se reconocen por el nombre del archivo; sin probar con fotos reales |

## Qué hace

- Lee de cada RAW y JPG el modelo de cámara y la hora de captura, con fracciones de segundo.
- Conserva el RAW si algún JPG tiene la misma cámara y hora, o el mismo nombre.
- En caso de duda, conserva el RAW; por ejemplo, en una ráfaga si el JPG no indica la fracción de segundo.
- Mueve los archivos XMP junto con su RAW.

## Requisitos y dependencias

| Qué | ¿Obligatorio? | Cómo conseguirlo |
| --- | --- | --- |
| Windows 10 / 11 | Sí | Probado en Windows 11 |
| ExifTool | Sí | `winget install OliverBetz.ExifTool` |
| Python 3.11+ | No | Solo para ejecutar el código: Python 3.11 o posterior. El ZIP no lo necesita. |

## Inicio rápido

![Cuatro pasos: elegir, simular, mover y deshacer](images/steps.png)

1. Instala ExifTool con el comando de arriba.
2. Descarga el ZIP, extráelo y abre **raw_cleanup.exe**.
3. Arrastra la carpeta de los RAW y después la de los JPG exportados.
4. Lee el recuento. Escribe `YES` para mover los archivos.
5. Revisa la carpeta `_not_exported`. Bórrala tú cuando estés seguro.

## Qué protege tus datos

- Los archivos pasan a `<carpeta>_not_exported`, en el mismo disco. `--undo` los devuelve.
- Se detiene si no encuentra ningún JPG, si nada coincide o si hay JPG sin fecha y sin un nombre que coincida.
- Nunca sobrescribe un archivo.
- No se sube nada a internet.

## Línea de comandos

```powershell
git clone https://github.com/johhhnny-sins/raw-cleanup
cd raw-cleanup
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export" --run
py raw_cleanup.py "D:\Wedding\RAW" --undo
```

Puedes usar `--jpg` varias veces, por ejemplo para las exportaciones del álbum y de redes sociales.

## Úsalo con Claude Code, Codex u otra IA de terminal

[`AGENTS.md`](AGENTS.md) le indica al agente cómo trabajar de forma segura. Abre tu herramienta en la carpeta clonada y pega:

> Lee AGENTS.md. Ejecuta la simulación, explícame el resultado y pregúntame antes de cambiar nada.

## Comparación con otras herramientas

| Herramienta | Precio | ¿Encuentra el RAW de un JPG renombrado? |
|---|---|---|
| **Raw Cleanup** | **Gratis** | **Sí, por cámara y hora de captura: 285 de 288 en una prueba real** |
| [RAW and JPEG Pair Cleaner](https://flaviocopes.com/apps/raw-and-jpeg-pair-cleaner/) | $19 | No, según su propia página |
| [dRAW](https://foxp.github.io/dRAW) | Gratis | No, compara por el nombre del archivo |

Comprobado el 30 de diciembre de 2026. Pair Cleaner tiene ventana y también funciona en Mac. Raw Cleanup se usa desde la línea de comandos.

En otro evento real, revisar 1.932 archivos RAW (56 GB) tardó 37 segundos. Ninguno de los 45 JPG entregados tenía el nombre de un RAW; Raw Cleanup encontró 41 y conservó los 70 RAW de esos mismos segundos. Los otros 4 no tenían fecha de captura, así que se detuvo y avisó.

## Preguntas frecuentes

**¿Por qué se detiene con los JPG sin fecha?** No se puede saber cuáles son sus RAW, y parecerían sin usar. Exporta con metadatos o añade `--allow-undated` si esos archivos no son de esta sesión.

**¿Cambia mi catálogo de Lightroom?** No. Lightroom mostrará las fotos movidas como no encontradas. `--undo` las devuelve.

**¿Tiene en cuenta las estrellas o las etiquetas de color?** No. La única regla es si existe un JPG exportado.

## Más herramientas gratuitas

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.es.md): Copia tarjetas SD a dos discos y verifica cada archivo
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.es.md): Exposición y balance de blancos por lotes en Lightroom Classic, aprendidos de tus propias ediciones
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.es.md): Reduce las fotos JPG entregadas a cerca de un tercio, con opción de deshacer
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.es.md): Copia fotos de un móvil Android al PC por USB, con verificación
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.es.md): Desactiva el bloatware de Android por ADB, sin root y reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.es.md): Libera memoria en un televisor LG webOS con root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.es.md): Convierte la radio extranjera en texto en tu PC, con un servidor MCP para Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.es.md): Guarda en Git el historial de tus páginas y entradas de WordPress

## Contribuir

Abre un [issue](../../issues) con el modelo de tu cámara, el formato RAW y el mensaje que apareció. No publiques fotos de clientes ni `_raw_cleanup.csv`, que contiene la lista de tus archivos.

¿Tienes una pregunta o una idea? Escríbela en [Discussions](../../discussions).

## Licencia

[PolyForm Noncommercial 1.0.0](LICENSE). Gratis, también para tus propios trabajos de foto y vídeo pagados. Si quieres venderlo, ofrecerlo como servicio o incluirlo en un producto comercial, pregunta antes en un [issue](../../issues). Proyecto independiente, sin relación con Adobe, Nikon, Canon, Sony, ExifTool. Úsalo bajo tu propia responsabilidad.

El banner usa dos fotos de Pixabay ([foto principal](https://pixabay.com/photos/analog-background-black-camera-214500/), [pulgar hacia arriba](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), que siguen sujetas a la [licencia de contenido de Pixabay](https://pixabay.com/service/license-summary/).
