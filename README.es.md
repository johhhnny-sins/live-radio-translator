# Live Radio Translator: radio extranjera a texto en tu PC, con servidor MCP para Claude

![Una radio portátil de transistores delante de las palabras Live Radio Translator](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · **Español** · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Live Radio Translator escucha una emisora de internet y escribe lo que se dice, con Whisper y en tu propio ordenador. Puede traducir al inglés por sí solo. Con Claude, puedes preguntar en tu idioma qué se ha dicho en los últimos minutos.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-17695D?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Deja una propina" height="46"></a>
</p>

**Por qué esta**

- **Hecha para radio en directo**: le das la dirección de la emisión y empieza
- **Pregúntale a Claude**: un conector te permite preguntar qué se dijo en los últimos minutos
- **En tu PC**: la voz se convierte en texto localmente y el sonido no se guarda

> [!NOTE]
> **Versión inicial (0.1).** El reconocimiento de voz se equivoca, sobre todo con nombres, cifras y música de fondo. No te fíes de él para información urgente u oficial.

![Demostración: Live Radio Translator](images/demo.gif)

## Qué se ha probado

| Configuración | Resultado |
| --- | --- |
| Una emisora de noticias en francés, modelo `small`, solo con el procesador | Texto en francés y una traducción al inglés aprovechable |
| El servidor MCP, con un cliente de prueba | Devolvió la transcripción |
| Claude Desktop, entrada de audio de la tarjeta de sonido, otros idiomas | Sin probar |

## Qué hace

- Se conecta a emisiones mp3, aac y m3u8, y vuelve a conectarse si se cortan.
- Detecta el idioma o usa el que indiques con `--language`.
- Escribe el texto cada 15 segundos, con la hora.
- Ofrece a Claude una herramienta, `radio_transcript`, con el texto de los últimos minutos.

## Requisitos y dependencias

| Qué | ¿Obligatorio? | Cómo conseguirlo |
| --- | --- | --- |
| Windows, macOS, Linux | Sí | Probado en Windows 11 |
| uv | Sí | `winget install astral-sh.uv`. También instala Python y los paquetes. |
| Git | Sí | `winget install Git.Git` |
| Modelo Whisper | Sí | Se descarga la primera vez; unos 0,5 GB para `small` |
| Conexión a internet | Sí | Para la emisión de radio |
| Claude Code o Claude Desktop | Opcional | Para hacer preguntas y traducir a otros idiomas |

## Inicio rápido

![Tres pasos: emisión, escucha y traducción](images/steps.png)

1. Instala uv con el comando de arriba y abre una terminal nueva.
2. Busca la dirección de la **emisión**, no la de la página web. Suele terminar en `.mp3`, `.aac` o `.m3u8`.
3. Ejecuta el primer comando de abajo y espera a que se descargue el modelo.
4. Añade `--english` para el inglés. Para otro idioma, conecta la herramienta a Claude Code con el último comando y pregunta: «¿Qué se ha dicho en la radio en los últimos 10 minutos?»

## Qué protege tus datos

- El sonido se procesa en tu ordenador y no se guarda.
- El texto queda en memoria y desaparece al cerrar el programa.
- Si usas Claude, el texto que pida se envía a Claude.
- Escucha solo emisoras y audio que tengas permiso para usar, y no vuelvas a publicar su contenido.

## Línea de comandos

```powershell
git clone https://github.com/johhhnny-sins/live-radio-translator
cd live-radio-translator
uv run radio.py --url https://example.com/live.mp3
uv run radio.py --url https://example.com/live.mp3 --english
uv run radio.py --url https://example.com/live.mp3 --language bg --model medium
uv run radio.py --devices
claude mcp add live-radio -- uv run "C:\path\to\radio.py" --url https://example.com/live.mp3 --mcp
```

Modelos, del más rápido al más preciso: `tiny`, `base`, `small`, `medium`, `large-v3`. El texto llega con al menos 15 segundos de retraso.

## Úsalo con Claude Code, Codex u otra IA de terminal

[`AGENTS.md`](AGENTS.md) le indica al agente cómo trabajar de forma segura. Abre tu herramienta en la carpeta clonada y pega:

> Lee AGENTS.md. Pon la radio de esta dirección, espera las primeras líneas y dime en mi idioma de qué están hablando:

## Comparación con otras herramientas

| Herramienta | Espacio en Windows |
|---|---|
| **Live Radio Translator** | **Unos 0,8 GB, con paquetes y modelo** |
| [Buzz 1.4.5](https://github.com/chidiwilliams/buzz) | Descarga de 2,7 GB, más el modelo |
| [LocalVocal 0.6.2](https://github.com/locaal-ai/obs-localvocal) | Descarga de 100 MB, más OBS |

Comprobado el 30 de diciembre de 2026. Buzz tiene ventana y también transcribe archivos y el micrófono. LocalVocal sirve para subtítulos en OBS. Esta herramienta es para radio en directo y puede conectarse a Claude.

Primer texto de una emisora: 6 pasos aquí, de 11 a 14 en Buzz, contados en las dos guías oficiales.

## Preguntas frecuentes

**Se queda atrás respecto a la radio.** Usa un modelo más pequeño: `--model base`.

**El texto es incorrecto.** Indica el idioma con `--language` y prueba `--model medium`.

**¿Puede traducir a mi idioma?** Whisper solo traduce al inglés. Claude puede traducir el texto a otros idiomas.

**¿Necesita tarjeta gráfica?** No, funciona con el procesador.

## Más herramientas gratuitas

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.es.md): Copia tarjetas SD a dos discos y verifica cada archivo
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.es.md): Exposición y balance de blancos por lotes en Lightroom Classic, aprendidos de tus propias ediciones
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.es.md): Encuentra las fotos RAW que nunca exportaste y las aparta
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.es.md): Reduce las fotos JPG entregadas a cerca de un tercio, con opción de deshacer
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.es.md): Copia fotos de un móvil Android al PC por USB, con verificación
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.es.md): Desactiva el bloatware de Android por ADB, sin root y reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.es.md): Libera memoria en un televisor LG webOS con root
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.es.md): Guarda en Git el historial de tus páginas y entradas de WordPress

## Contribuir

Abre un [issue](../../issues) con la dirección de la emisión, el idioma y el mensaje que apareció.

¿Tienes una pregunta o una idea? Escríbela en [Discussions](../../discussions).

## Licencia

[PolyForm Noncommercial 1.0.0](LICENSE). Gratis para uso no comercial. Para uso comercial, pregunta antes en un [issue](../../issues). Proyecto independiente, sin relación con OpenAI, Anthropic, RFI. Úsalo bajo tu propia responsabilidad.

El banner usa dos fotos de Pixabay ([foto principal](https://pixabay.com/photos/transistor-radio-receiver-portable-2666935/), [pulgar hacia arriba](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), que siguen sujetas a la [licencia de contenido de Pixabay](https://pixabay.com/service/license-summary/).
