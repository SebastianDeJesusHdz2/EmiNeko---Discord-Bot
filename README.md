# EmiNeko

Bot de Discord en español para decidir qué jugar con amigos, organizar reuniones, escuchar música en voz, compartir una sala de video sincronizado y coleccionar cartas de anime (TCG). Guarda las bibliotecas, los votos, las fotografías y los recordatorios localmente en SQLite en el equipo donde lo ejecutas. El panel interactivo `/inicio` permite recorrer todas sus funciones desde Discord.

![EmiNeko y sus seis reacciones chibi](assets/emineko/kit_discord/vista_previa.png)

**[Guía detallada paso a paso](PASO_A_PASO.md)** · **[Referencia de los 92 comandos](COMANDOS.md)** · **[Kit visual de Emi](assets/emineko/kit_discord/LEEME.md)** · **[Stickers de Julie](assets/JuliNeko/LEEME.md)**

---

Para instalar en un servidor o ejecutar el bot fuera de tu PC, consulta la [guía de Linux y alojamiento](PASO_A_PASO.md#8-linux-y-alojamiento-fuera-de-tu-pc).

## Tabla de contenidos

1. [Requisitos previos](#1-requisitos-previos)
2. [Configuración de la aplicación en Discord Developer Portal](#2-configuración-de-la-aplicación-en-discord-developer-portal)
3. [Instalación paso a paso en Windows](#3-instalación-paso-a-paso-en-windows)
4. [Variables de entorno (`.env`)](#4-variables-de-entorno-env)
5. [Ejecución manual e inicio silencioso con Discord](#5-ejecución-manual-e-inicio-silencioso-con-discord)
6. [Primeros comandos y configuración del servidor](#6-primeros-comandos-y-configuración-del-servidor)
7. [Personalidades: Emi y Julie](#7-personalidades-emi-y-julie)
8. [Configuración de integraciones opcionales](#8-configuración-de-integraciones-opcionales)
   - [Puente con Playnite (Steam, Epic, GOG, Xbox, itch.io)](#81-puente-con-playnite-steam-epic-games-gog-xbox-e-itchio)
   - [Importación directa desde Steam](#82-importación-directa-desde-steam)
   - [Cine, series y alertas con TMDB y CheapShark](#83-cine-series-y-alertas-con-tmdb-y-cheapshark)
   - [Sala web de video sincronizado (`/sala`)](#84-sala-web-de-video-sincronizado-sala)
9. [Módulos y funciones principales](#9-módulos-y-funciones-principales)
10. [Recordatorios persistentes al volver a Discord](#10-recordatorios-persistentes-al-volver-a-discord)
11. [Diagnóstico, pruebas, respaldos y privacidad](#11-diagnóstico-pruebas-respaldos-y-privacidad)
12. [Solución de problemas frecuentes](#12-solución-de-problemas-frecuentes)
13. [Créditos y licencia](#13-créditos-y-licencia)

---

## 1. Requisitos previos

- **Sistema operativo**: Windows 10 u 11 (64 bits) o Linux con Python 3.12 y FFmpeg disponible.
- **Python 3.12**: Instalado desde [python.org](https://www.python.org/downloads/) marcando la casilla **Add python.exe to PATH**. Puedes comprobarlo en PowerShell con:
  ```powershell
  python --version
  ```
- **Cuenta y aplicación de Discord**: Acceso al [Discord Developer Portal](https://discord.com/developers/applications) y permisos de administración (`Manage Server`) en el servidor donde quieras invitar a tu bot.
- **Audio / FFmpeg**: No necesitas instalar FFmpeg por separado; `instalar.bat` descarga e integra automáticamente el binario mediante `imageio-ffmpeg` dentro del entorno virtual `.venv`.

---

## 2. Configuración de la aplicación en Discord Developer Portal

1. Entra en [Discord Developer Portal](https://discord.com/developers/applications) y pulsa **New Application** (o selecciona una aplicación propia existente).
2. Ve a la pestaña **Bot**:
   - En la sección **Privileged Gateway Intents**, activa obligatoriamente:
     - ✅ **Server Members Intent**
     - ✅ **Message Content Intent**
   - Guarda los cambios (**Save Changes**).
   - Pulsa **Reset Token** (o copia el token al crear el bot) y guárdalo de forma segura; lo usarás en `DISCORD_TOKEN` dentro del archivo `.env`.
3. Ve a **OAuth2 → URL Generator** (o **Installation**):
   - Marca los ámbitos (**Scopes**):
     - ✅ `bot`
     - ✅ `applications.commands`
   - En **Bot Permissions**, selecciona:
     - **Texto**: `View Channels`, `Send Messages`, `Embed Links`, `Attach Files`, `Read Message History`.
     - **Voz**: `Connect`, `Speak`.
4. Copia la URL generada, ábrela en tu navegador e invita al bot a tu servidor de Discord.

---

## 3. Instalación paso a paso en Windows

1. Clona este repositorio o descarga y descomprime el archivo ZIP:
   ```powershell
   git clone https://github.com/SebastianDeJesusHdz2/EmiNeko---Discord-Bot.git
   cd EmiNeko---Discord-Bot
   ```
2. Ejecuta `instalar.bat` (con doble clic o desde PowerShell con `.\instalar.bat`). El instalador realiza automáticamente lo siguiente:
   - Crea el entorno virtual aislado en `.venv`.
   - Instala las dependencias de [`requirements.txt`](requirements.txt) (`discord.py[voice]`, `PyNaCl`, `yt-dlp`, `imageio-ffmpeg`, `Pillow`, `aiohttp`, `python-dotenv`, `tzdata`, `requests`).
   - Crea tu archivo local `.env` a partir de la plantilla [`.env.example`](.env.example) si aún no existe.
   - Ejecuta [`preparar_playnite.py`](preparar_playnite.py) para crear las carpetas locales `data/` y `.secrets/`, y generar `playnite_bridge/config.json` con la ruta absoluta de tu instalación.
   - Ejecuta [`diagnostico.py`](diagnostico.py) para verificar que todos los módulos y la síntesis PCM de FFmpeg funcionan correctamente.
3. Abre el archivo `.env` con un editor de texto y pega el token de tu bot en `DISCORD_TOKEN`:
   ```dotenv
   DISCORD_TOKEN=TU_TOKEN_REAL_AQUI
   ```

---

## 4. Variables de entorno (`.env`)

El archivo `.env` controla las credenciales y módulos locales. Nunca se sube a Git.

| Variable | Obligatoria | Valor por defecto | Descripción |
|---|---|---|---|
| `DISCORD_TOKEN` | **Sí** | `PEGA_TU_TOKEN_AQUI` | Token del bot obtenido en Discord Developer Portal (**Bot → Token**). |
| `BOT_PREFIX` | No | `!` | Prefijo para comandos de texto clásicos (además de los comandos `/` de barra). |
| `BOT_DB_PATH` | No | `otakubot_data.db` | Ruta del archivo SQLite donde se guarda todo el progreso, cartas y memoria. |
| `STEAM_API_KEY` | No | *(vacío)* | Clave de [Steam Web API](https://steamcommunity.com/dev/apikey) para usar `/steam`. |
| `TMDB_TOKEN` | No | *(vacío)* | **API Read Access Token** (Bearer) de [TMDB](https://www.themoviedb.org/settings/api) para `/buscar_cine`, `/dondever` y alertas de cine/series. |
| `PLAYNITE_EXPORT_PATH` | No | `data/playnite.json` | Ruta al JSON exportado por Playnite (si vacía, usa `data/playnite.json`). |
| `PLAYNITE_DISCORD_USER_ID` | No | *(vacío)* | Tu ID numérico de usuario de Discord (16–19 dígitos). Lo rellena `vincular_playnite.bat`. |
| `EMI_WEB_ENABLED` | No | `0` | Pon `1` para activar el servidor local de la sala de video sincronizado (`/sala`). |
| `EMI_WEB_HOST` | No | `127.0.0.1` | Interfaz de escucha del servidor web de `/sala`. Mantén `127.0.0.1`. |
| `EMI_WEB_PORT` | No | `8765` | Puerto TCP local de la sala web. |
| `EMI_WEB_PUBLIC_URL` | No | `http://127.0.0.1:8765` | URL base que se entrega al crear una `/sala` (o la URL HTTPS de tu túnel `cloudflared`). |

> [!IMPORTANT]
> Reinicia el bot cada vez que modifiques `.env` para que los cambios surtan efecto.

---

## 5. Ejecución manual e inicio silencioso con Discord

Puedes elegir entre iniciar el bot manualmente cuando quieras o dejar que se active automáticamente en segundo plano solo cuando abras Discord.

### Opción A · Ejecución manual (`iniciar_bot.bat`)

- Haz doble clic en `iniciar_bot.bat`.
- Se abrirá una ventana de consola que mantendrá a EmiNeko activo mientras permanezca abierta. Para detenerlo, cierra la ventana o pulsa `Ctrl + C`.
- El bloqueo de instancia (`data/instance.lock`) evita que se abran por accidente dos copias simultáneas del mismo proyecto.

### Opción B · Inicio automático y silencioso al abrir Discord (`configurar_inicio_discord.bat`)

1. Asegúrate de haber completado `instalar.bat`, configurado `DISCORD_TOKEN` en `.env` y probado una vez `iniciar_bot.bat`.
2. Ejecuta una sola vez `configurar_inicio_discord.bat`.
3. ¿Cómo funciona en tu equipo?
   - Se genera un lanzador silencioso del subsistema gráfico de Windows (`wscript.exe` → `data/iniciar_vigilancia.vbs` → `vigilar_discord.ps1`) y un acceso directo en la carpeta `Inicio` de tu usuario (`EmiNeko con Discord.lnk`).
   - **Sin ventanas al encender la computadora**: Al iniciar sesión en Windows **no se abre ni parpadea ninguna ventana de CMD o PowerShell**, y el bot **no se conecta al prender la PC** si Discord está cerrado.
   - **Se enciende solo al abrir Discord**: El supervisor ligero en segundo plano detecta en un par de segundos cuando abres el cliente de escritorio de **Discord**, **Discord PTB** o **Discord Canary** y arranca a EmiNeko de forma completamente invisible.
   - **Se apaga al salir de Discord**: Cuando cierras Discord por completo (clic derecho en el icono de Discord en la bandeja del sistema → **Salir de Discord**), el supervisor envía una señal de cierre limpio para que el bot guarde su estado y se desconecte.
4. **Registros en segundo plano**: Puedes consultar `logs/emineko.log` y `logs/autoarranque.err.log` si necesitas revisar la conexión.
5. **Cómo desactivarlo**: Abre PowerShell en la carpeta del proyecto y ejecuta:
   ```powershell
   .\configurar_inicio_discord.bat -Desactivar
   ```
   Esto elimina el acceso directo del inicio de Windows, retira el lanzador local y cierra ordenadamente el bot iniciado por la supervisión.

---

## 6. Primeros comandos y configuración del servidor

Una vez que el bot esté conectado en tu servidor:

1. **Panel interactivo**: Escribe `/inicio` en cualquier canal. Se abrirá un menú privado (efímero) con selector de categorías.
2. **Comprobar estado**: Ejecuta `/estado` para ver qué módulos opcionales están activos (`Steam`, `TMDB`, `Puente Playnite`, `FFmpeg`, `Sala web`).
3. **Zona horaria del servidor**: Configura la zona horaria para que los recordatorios, la agenda, las reuniones y las sorpresas usen tu hora local (por defecto `America/Mexico_City`):
   ```text
   /configurar clave:zona_horaria valor:America/Mexico_City
   ```
4. **Rol DJ (opcional)**: Si quieres que solo un rol específico (o quienes administran el servidor) pueda pausar, saltar, mezclar o modificar la cola de música:
   ```text
   /configurar clave:rol_dj valor:ID_NUMERICO_DEL_ROL
   ```
5. **Primer recorrido sugerido**:
   - Reclama tu recompensa diaria con `/diario` y revisa tu saldo con `/saldo`.
   - Abre `/tienda`, invoca personajes con `/tirar` y explora tu inventario con `/coleccion`.
   - Agrega un juego a tu biblioteca personal con `/biblioteca accion:agregar titulo:Terraria detalle:Steam`.

---

## 7. Personalidades: Emi y Julie

EmiNeko cuenta con dos voces que comparten la misma aplicación de Discord, base de datos, inventario y comandos:

- **Emi** (`emi`, voz predeterminada): Tímida, amable y cuidadosa; te explica las cosas paso a paso.
- **Julie** (`julie`): Más directa, atrevida y juguetona.

### Comandos de personajes y conversación

- **Cambiar de voz** (se guarda individualmente por usuario):
  ```text
  /voz personaje:emi
  /voz personaje:julie
  ```
- **Charlar sin servicios de IA externos**:
  - Usa `/hablar mensaje:hola`.
  - Envía un mensaje directo al bot o menciona al bot al principio de un mensaje en el servidor (`@EmiNeko ¿qué jugamos hoy?`).
  - Las respuestas se seleccionan localmente según el tema detectado, sin requerir claves ni cuotas de modelos externos.
- **Decisiones rápidas**:
  - Sortear opciones: `/elige opciones:Terraria | Hades | Stardew Valley`
  - Tirar un dado (2 a 1,000 caras): `/dado caras:20`
- **Mensajes sorpresa en el servidor** (requiere permiso `Manage Server`; apagado por defecto):
  ```text
  /sorpresas accion:activar canal:#general horas:12 personaje:ambas zona:America/Mexico_City
  /sorpresas accion:ver
  /sorpresas accion:apagar
  ```
  Publica preguntas o retos de conversación únicamente dentro del horario diurno (09:00 a 21:00 de la zona configurada).
- **Recursos visuales para Discord**:
  - Emojis y recursos Rich Presence de Emi en [`assets/emineko/kit_discord/LEEME.md`](assets/emineko/kit_discord/LEEME.md).
  - Stickers transparentes (320 × 320) e ilustraciones originales de Julie en [`assets/JuliNeko/LEEME.md`](assets/JuliNeko/LEEME.md).

---

## 8. Configuración de integraciones opcionales

El bot funciona de inmediato sin claves adicionales. Puedes activar cualquiera de las siguientes integraciones gratuitas cuando lo necesites:

### 8.1. Puente con Playnite (Steam, Epic Games, GOG, Xbox e itch.io)

Permite sincronizar automáticamente tus bibliotecas de múltiples tiendas en tu biblioteca privada de EmiNeko sin pagar claves de API:

1. Instala [Playnite](https://playnite.link/), añade los complementos de tus tiendas (**Steam, Epic Games, GOG, Xbox, itch.io**), inicia sesión en cada una y actualiza tu biblioteca en Playnite.
2. Cierra Playnite.
3. Si moviste la carpeta del bot después de instalar, ejecuta primero:
   ```powershell
   .\.venv\Scripts\python.exe preparar_playnite.py
   ```
   Esto actualiza `playnite_bridge/config.json` con la ruta absoluta a `data/playnite.json`.
4. Copia la carpeta **`playnite_bridge`** completa (incluyendo `EmiNeko.psm1`, `extension.yaml` y **`config.json`**) dentro del directorio `Extensions` de Playnite:
   - Instalación estándar: `%APPDATA%\Playnite\Extensions\playnite_bridge`
   - Instalación portable: `<Carpeta de Playnite>\Extensions\playnite_bridge`
5. Abre Playnite y en el menú principal entra en **Extensiones → EmiNeko → Exportar biblioteca a EmiNeko**.
   - Verifica que se haya creado `data/playnite.json`. A partir de ese momento, la extensión exportará automáticamente cada vez que actualices la biblioteca o cierres un juego en Playnite.
6. En Discord, activa **Ajustes de usuario → Avanzado → Modo desarrollador**, haz clic derecho sobre tu propio perfil y pulsa **Copiar ID de usuario**.
7. Ejecuta `vincular_playnite.bat` en la carpeta del bot y pega tu ID numérico de usuario de Discord.
   - El script importará tus juegos y guardará `PLAYNITE_DISCORD_USER_ID` en `.env`.
8. En Discord, usa `/biblioteca` para ver todos tus juegos, `/biblioteca detalle:Epic` para filtrar por tienda, `/quejuego plataforma:Steam estado:pendiente` para recibir sugerencias o `/encomun usuario:@amigo` para comparar coincidencias con consentimiento.
   - También puedes importar cualquier archivo JSON manualmente desde Discord con `/importar_juegos archivo:playnite.json`.

### 8.2. Importación directa desde Steam

Si prefieres importar Steam directamente sin Playnite:

1. Obtén una clave en [Steam Web API Key](https://steamcommunity.com/dev/apikey) y ponla en `STEAM_API_KEY` dentro de `.env`.
2. En la configuración de privacidad de tu perfil de Steam, asegúrate de que **Detalles de los juegos** esté en **Público**.
3. Reinicia el bot y ejecuta en Discord:
   ```text
   /steam steamid:TU_STEAMID64_DE_17_DIGITOS
   ```
*(Nota: Elige una sola vía principal para Steam, ya que Playnite y la API directa de Steam usan identificadores distintos).*

### 8.3. Cine, series y alertas con TMDB y CheapShark

1. Crea una cuenta gratuita en [The Movie Database (TMDB)](https://www.themoviedb.org/settings/api), solicita una clave de desarrollador para uso personal no comercial y copia el **API Read Access Token** (token largo Bearer) en `TMDB_TOKEN` dentro de `.env`.
2. *(Opcional)* Si deseas que `/creditos` muestre el logotipo oficial de TMDB, guárdalo en `assets/tmdb.png`.
3. Reinicia el bot y utiliza:
   - Buscar ficha e ID de TMDB: `/buscar_cine busqueda:Alien tipo:pelicula` (o `tipo:serie`).
   - Guardar en tu lista `/cine`: `/buscar_cine tipo:pelicula guardar:ID_TMDB`.
   - Consultar en qué plataformas de streaming está disponible por país (datos de JustWatch vía TMDB):
     ```text
     /dondever identificador:ID_TMDB tipo:pelicula pais:MX
     ```
   - Crear alertas de cambio de estreno en TMDB (revisadas cada hora, aviso por mensaje directo):
     ```text
     /alertas accion:crear tipo:pelicula objetivo:ID_TMDB
     /alertas accion:crear tipo:serie objetivo:ID_TMDB
     ```
4. **Alertas de ofertas de juegos en USD (CheapShark, no requiere clave)**:
   - Busca el identificador del juego: `/alertas accion:buscar objetivo:Terraria`
   - Crea la alerta con tu precio máximo en USD: `/alertas accion:crear tipo:precio objetivo:GAMEID limite:5`
   - Asegúrate de permitir mensajes directos de miembros del servidor para recibir las notificaciones.

### 8.4. Sala web de video sincronizado (`/sala`)

Permite sincronizar la reproducción, pausa y posición de un video de YouTube en los navegadores de los participantes:

1. **Para uso local en la misma PC**, añade o activa en `.env`:
   ```dotenv
   EMI_WEB_ENABLED=1
   EMI_WEB_HOST=127.0.0.1
   EMI_WEB_PORT=8765
   EMI_WEB_PUBLIC_URL=http://127.0.0.1:8765
   ```
2. **Para uso con amigos fuera de tu red local**, mantén `EMI_WEB_HOST=127.0.0.1`, instala `cloudflared` ([guía oficial de Quick Tunnels](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/)) y ejecuta en una consola:
   ```powershell
   cloudflared tunnel --url http://127.0.0.1:8765
   ```
   Copia la URL `https://....trycloudflare.com` que te entregue, colócala en `EMI_WEB_PUBLIC_URL` dentro de `.env` y reinicia el bot manteniendo abierto el túnel.
3. En Discord:
   - Crear sala (caduca a las 24 horas): `/sala accion:crear url:https://www.youtube.com/watch?v=ID_DEL_VIDEO`
   - Obtener el enlace privado (incluye el token después de `#`): `/sala accion:enlace`
   - Controlar la reproducción: `/sala accion:pausa`, `/sala accion:reanudar`, `/sala accion:ir segundos:90`
   - Invalidar el enlace y cerrar la sala: `/sala accion:cerrar`

---

## 9. Módulos y funciones principales

La lista completa de los **92 comandos** híbridos (`/` y prefijo `!`) se encuentra en **[COMANDOS.md](COMANDOS.md)**.

| Módulo | Comandos destacados | Descripción |
|---|---|---|
| **Colección y Gacha TCG** | `/diario`, `/saldo`, `/tienda`, `/comprar`, `/tirar`, `/probabilidades`, `/coleccion`, `/carta`, `/mejorar`, `/vender`, `/bloquear`, `/favorita`, `/album`, `/album_anime` | Economía con monedas del juego y cristales, sobres `SR+`/`SSR+`, protección de cartas y álbumes comparados con el catálogo de Jikan/MyAnimeList. |
| **Combate, Raids, Arena y Mercado** | `/equipar`, `/mazo`, `/batalla`, `/raid`, `/arena`, `/mercado`, `/intercambiar`, `/misiones`, `/expedicion`, `/logros`, `/cosmeticos`, `/ranking`, `/historial` | Duelos tácticos por turnos, jefe cooperativo diario por servidor (`/raid`), clasificación mensual normalizada (`/arena`), mercado atómico con confirmación y expediciones de 2 horas. |
| **Biblioteca y Juegos** | `/biblioteca`, `/importar_juegos`, `/steam`, `/quejuego`, `/encomun`, `/indie`, `/juegos_gratis`, `/ofertas_juegos`, `/partida`, `/equipo`, `/torneo` | Gestión de biblioteca multi-plataforma, comparación con consentimiento entre amigos, cuadros de torneo persistentes y reparto de equipos. |
| **Organización y Comunidad** | `/encuesta`, `/votar`, `/disponibilidad`, `/evento`, `/reunion`, `/recordatorio`, `/recurrente`, `/agenda`, `/tareas` | Encuestas, votación de horarios múltiples, eventos con límite de plazas, lista de espera automática y aviso 10 minutos antes. |
| **Audio en voz y Sala web** | `/play`, `/audio`, `/cola`, `/ahora`, `/pausa`, `/reanudar`, `/saltar`, `/mezclar`, `/quitar`, `/salir`, `/youtube`, `/sala` | Reproducción de audio en canales de voz con cola persistente en SQLite (`/audio accion:restaurar`), controles con botones y sala web sincronizada. |
| **Cine, Series y Anime** | `/cine`, `/buscar_cine`, `/dondever`, `/quevemos`, `/alertas`, `/anime`, `/recomendar_anime`, `/temporada`, `/vincular_mal`, `/mal`, `/wiki`, `/trivia`, `/reaccion` | Seguimiento de capítulos/películas, consulta de plataformas regionales, perfiles de MyAnimeList, búsquedas en Jikan/AniList/Fandom y trivia. |
| **Fotografía y Concursos** | `/foto`, `/fotografia`, `/concurso` | Galería privada que limpia coordenadas GPS y metadatos sensibles conservando datos técnicos (`Make`, `Model`, `LensModel`, exposición, ISO), comparación visual y concursos del servidor. |
| **Memoria y Privacidad** | `/memoria`, `/preguntar`, `/sesion`, `/resumen`, `/datos`, `/privacidad`, `/estado`, `/configurar`, `/creditos` | Notas privadas con búsqueda local (`/preguntar`), sesiones de reunión que **solo registran mensajes de quienes ejecutan `/sesion accion:aceptar`**, exportación JSON y borrado personal. |

---

## 10. Recordatorios persistentes al volver a Discord

- Todos los avisos creados con `/recordatorio`, `/recurrente` o `/evento` se guardan en SQLite.
- Al conectarse, EmiNeko revisa los recordatorios pendientes:
  - Los que vencieron mientras el bot estaba apagado se entregan en su canal indicando **`Recordatorio atrasado`** junto con su fecha original.
  - Si un recordatorio `/recurrente` acumuló varias repeticiones mientras estabas fuera, envía **un único aviso atrasado** y retoma su siguiente horario futuro sin inundar el canal.
  - Los recordatorios futuros esperan normalmente hasta su hora programada.
- Usa `/agenda periodo:hoy` para ver los avisos del día y los atrasados, `/agenda periodo:atrasados` para listar solo los vencidos, o `/agenda cancelar:ID` para eliminar un aviso.

---

## 11. Diagnóstico, pruebas, respaldos y privacidad

- **Diagnóstico rápido (`diagnostico.bat`)**:
  Comprueba paquetes instalados, síntesis de audio con FFmpeg y presencia de variables en `.env` sin mostrar secretos. Para validar en vivo tus credenciales en modo solo lectura:
  ```powershell
  .\.venv\Scripts\python.exe diagnostico.py --discord --tmdb
  ```
- **Suite de verificación (`verificar.bat`)**:
  Ejecuta las 23 pruebas unitarias y de integración (`test_emineko.py`, `test_complete.py`, `test_playnite.py`) sobre bases SQLite temporales aisladas, valida el esquema y límite de comandos slash (`verify_commands.py`) y regenera `COMANDOS.md`. También puedes probar el módulo de Playnite con:
  ```powershell
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\test_playnite_bridge.ps1
  ```
- **Copias de seguridad automáticas (`backups/`)**:
  Cada vez que EmiNeko inicia y detecta la base de datos existente, realiza un respaldo consistente de SQLite en `backups/` y conserva las **14 copias más recientes**.
  - Para crear una copia manual en cualquier momento:
    ```powershell
    .\.venv\Scripts\python.exe emi_runtime.py
    ```
  - Para respaldar tu galería fotográfica privada, conserva también la carpeta `data/photos/`.
- **Privacidad y exclusión en Git (`.gitignore` por lista permitida)**:
  El archivo [`.gitignore`](.gitignore) bloquea por defecto cualquier archivo nuevo y excluye explícitamente `.env`, `.secrets/`, `.venv/`, `*.db`, `data/`, `logs/`, `backups/` y `playnite_bridge/config.json`, garantizando que tus credenciales, bases de datos y fotos nunca se publiquen por error.
- **Control de datos del usuario en Discord**:
  - `/datos accion:exportar` descarga un archivo JSON privado con todos tus registros.
  - `/datos accion:borrar` solicita confirmación y elimina tus notas, fotografías, avisos, votos y mensajes de sesiones (conservando únicamente el estado contable del TCG para evitar duplicación de recompensas).

---

## 12. Solución de problemas frecuentes

| Problema | Causa y solución |
|---|---|
| Error `PrivilegedIntentsRequired` al iniciar | Entra a [Discord Developer Portal](https://discord.com/developers/applications) → **Bot** y activa **Server Members Intent** y **Message Content Intent**. |
| Los comandos `/` no aparecen en Discord | Verifica que invitaste al bot con el ámbito `applications.commands`, que el bot aparece conectado y que tu rol permite usar comandos de aplicación en ese canal. |
| Falla la reproducción de un enlace de YouTube en `/play` | Prueba otro enlace público de YouTube y actualiza `yt-dlp` dentro del entorno virtual con `.\.venv\Scripts\python.exe -m pip install -U yt-dlp`. |
| No llegan las alertas de `/alertas` | Las alertas se envían por mensaje directo cada hora; habilita **Permitir mensajes directos de miembros del servidor** en la configuración de privacidad del servidor en Discord. |
| Error `EmiNeko ya está en ejecución` | Ya hay una instancia activa usando `data/instance.lock` (por ejemplo, iniciada automáticamente al abrir Discord). Si quieres usar `iniciar_bot.bat` manualmente, cierra la instancia previa o desactiva temporalmente la supervisión. |

---

## 13. Créditos y licencia

**Idea y dirección del proyecto:** [SebastianDeJesusHdz2](https://github.com/SebastianDeJesusHdz2). EmiNeko nació de sus ideas para su comunidad. **El código y la documentación fueron creados íntegramente con IA por ChatGPT, mediante Codex de OpenAI**, a partir de sus propuestas, decisiones y pruebas de uso.

El código de EmiNeko se distribuye bajo la **[Apache License 2.0](LICENSE)**. Las dependencias conservan sus respectivas licencias. Los servicios externos y los datos e imágenes obtenidos de sus catálogos están sujetos a sus propias condiciones.
