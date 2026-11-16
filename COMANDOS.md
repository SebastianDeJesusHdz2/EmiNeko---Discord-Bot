# Comandos de EmiNeko

Total: 92 comandos. Usa `/inicio` para navegar.

## /agenda
Consulta todos tus avisos, los de hoy o los atrasados. También permite cancelar.
Prefijo: `!agenda [cancelar=0] ["todo"|"hoy"|"atrasados"=todo]`

## /ahora
Muestra el audio actual; no controla videos del navegador.
Prefijo: `!ahora `

## /album
Consulta tu colección agrupada por anime.
Prefijo: `!album `

## /album_anime
Consulta personajes faltantes de un anime según el catálogo de Jikan.
Prefijo: `!album_anime <anime_id>`

## /alertas
Avisos privados de precios USD y cambios de fecha de estreno.
Prefijo: `!alertas [accion=ver] [tipo=precio] [objetivo] [limite=0.0] [identificador=0]`

## /anime
Busca información detallada, puntuación y tráiler de cualquier anime.
Prefijo: `!anime <nombre>`

## /arena
Duelo automático con niveles normalizados y clasificación mensual.
Prefijo: `!arena [oponente]`

## /audio
Volumen, repetición, mover, vaciar, adelantar o restaurar cola guardada.
Prefijo: `!audio [accion=panel] [valor]`

## /ayuda
Abre la ayuda por tema con ejemplos de comandos.
Prefijo: `!ayuda [tema]`

## /batalla
Inicia un duelo táctico de cartas por turnos contra la IA o contra otro usuario.
Prefijo: `!batalla [oponente]`

## /biblioteca
Tu biblioteca personal. agregar: título + detalle (plataforma). estado: ID + detalle (pendiente
Prefijo: `!biblioteca [accion=ver] [titulo] [detalle] [identificador=0]`

## /bloquear
Protege una carta frente a venta e intercambio; repetir desbloquea.
Prefijo: `!bloquear <carta>`

## /buscar_cine
Busca películas o series en TMDB y guárdalas en tu lista.
Prefijo: `!buscar_cine [busqueda] [tipo=pelicula] [guardar=0]`

## /carta
Muestra todos los detalles, imagen y estadísticas de una carta por su ID.
Prefijo: `!carta <card_id>`

## /cine
Películas, series y anime. agregar: título + detalle. estado: ID + detalle (episodio/progreso/r
Prefijo: `!cine [accion=ayuda] [titulo] [detalle] [identificador=0]`

## /cola
Muestra las canciones pendientes en la cola de reproducción.
Prefijo: `!cola `

## /coleccion
Muestra tu colección de cartas de anime y tu mazo de combate.
Prefijo: `!coleccion [miembro]`

## /comprar
Compra un sobre o pack en la tienda usando tus Monedas Otaku.
Prefijo: `!comprar <codigo>`

## /concurso
Concurso fotográfico con plazo, participantes y votos persistentes.
Prefijo: `!concurso [accion=ver] [titulo] [horas=24] [identificador=0] [foto=0]`

## /configurar
Configura la zona horaria y el rol DJ del servidor.
Prefijo: `!configurar [clave=ver] [valor]`

## /cosmeticos
Compra y equipa títulos de perfil con cristales.
Prefijo: `!cosmeticos [accion=ver] [codigo]`

## /creditos
Fuentes, licencias y atribuciones de EmiNeko.
Prefijo: `!creditos `

## /dado
Tira un dado de 2 a 1,000 caras.
Prefijo: `!dado [caras=6]`

## /datos
Exporta o elimina tu memoria, fotos, avisos y mensajes registrados.
Prefijo: `!datos [accion=exportar]`

## /diario
Reclama tus Monedas Otaku y tiradas de Gacha diarias.
Prefijo: `!diario `

## /disponibilidad
Vota varios horarios; resultados persistentes.
Prefijo: `!disponibilidad [accion=ver] [horarios] [identificador=0] [opciones]`

## /dondever
Disponibilidad regional de película/serie según TMDB y JustWatch.
Prefijo: `!dondever <identificador> [tipo=pelicula] [pais=MX]`

## /elige
Elige al azar entre opciones separadas por |.
Prefijo: `!elige <opciones>`

## /encomun
Comparte tus coincidencias con la biblioteca de otro usuario con su consentimiento.
Prefijo: `!encomun <usuario>`

## /encuesta
Crear, consultar o cerrar una encuesta persistente.
Prefijo: `!encuesta [accion=ayuda] [pregunta] [opciones] [minutos=60] [identificador=0]`

## /equipar
Equipa hasta 3 cartas por su ID en tu mazo titular de batalla.
Prefijo: `!equipar [carta1_id] [carta2_id] [carta3_id]`

## /equipo
Reparte nombres en equipos aleatorios.
Prefijo: `!equipo <nombres> [equipos=2]`

## /estado
Estado del bot y módulos configurados.
Prefijo: `!estado `

## /evento
Reunión, partida o cineclub con plazas, lista de espera y recordatorio.
Prefijo: `!evento [accion=ver] [titulo] [fecha] [plazas=8] [detalle] [identificador=0]`

## /expedicion
Envía tu mazo y reclama una recompensa después de dos horas.
Prefijo: `!expedicion [accion=ver]`

## /favorita
Destaca una carta de tu colección en tu perfil.
Prefijo: `!favorita <carta>`

## /foto
Guarda y compara fotografías privadas o consulta su ficha EXIF.
Prefijo: `!foto [accion=ver] <archivo (upload a file)> [titulo=Fotografía] [identificador=0] [otra=0]`

## /fotografia
Bitácora de fotografía. agregar: título + detalle (equipo, técnica, referencia o enlace). estad
Prefijo: `!fotografia [accion=ayuda] [titulo] [detalle] [identificador=0]`

## /hablar
Charla con Emi o Julie por texto sin usar servicios de IA.
Prefijo: `!hablar [mensaje=hola]`

## /historial
Consulta compras del mercado y premios colectivos.
Prefijo: `!historial `

## /importar_juegos
Importa un JSON de Playnite/EmiNeko sin duplicar registros.
Prefijo: `!importar_juegos <archivo (upload a file)>`

## /indie
Recomienda una joya de los videojuegos Indie con precios actuales de Steam.
Prefijo: `!indie `

## /inicio
Panel principal y guía de EmiNeko.
Prefijo: `!inicio [tema]`

## /intercambiar
Propone un intercambio de cartas con otro jugador del servidor.
Prefijo: `!intercambiar <usuario> <mi_carta_id> <su_carta_id>`

## /juegos_gratis
Recomienda videojuegos 100% gratuitos usando FreeToGame API.
Prefijo: `!juegos_gratis [categoria]`

## /logros
Insignias automáticas y recompensas únicas en cristales.
Prefijo: `!logros `

## /mal
Muestra el perfil completo, estadísticas y favoritos de MyAnimeList.
Prefijo: `!mal [username]`

## /mazo
Guarda, lista y carga equipos de hasta tres cartas.
Prefijo: `!mazo [accion=ver] [nombre] [cartas]`

## /mejorar
Sube de nivel una de tus cartas usando tus Monedas Otaku.
Prefijo: `!mejorar <card_id>`

## /memoria
Notas y preferencias privadas. agregar: título + detalle. buscar: título. ver, borrar: ID, expo
Prefijo: `!memoria [accion=ayuda] [titulo] [detalle] [identificador=0]`

## /mercado
Compra y vende cartas con intercambio atómico y confirmación.
Prefijo: `!mercado [accion=ver] [carta=0] [precio=0] [identificador=0]`

## /mezclar
Mezcla la cola de audio.
Prefijo: `!mezclar `

## /misiones
Misión diaria de victorias con recompensa única.
Prefijo: `!misiones [accion=ver]`

## /ofertas_juegos
Busca las mejores ofertas actuales de juegos en PC vía CheapShark API.
Prefijo: `!ofertas_juegos [titulo]`

## /partida
Convocatorias del servidor. agregar: juego + detalle (horario, plazas, plataforma). ver, unirme
Prefijo: `!partida [accion=ayuda] [titulo] [detalle] [identificador=0]`

## /pausa
Pausa la música actual.
Prefijo: `!pausa `

## /perfil
Tu perfil de EmiNeko y progreso TCG.
Prefijo: `!perfil `

## /play
Reproduce música o el audio de un video de YouTube en tu canal de voz.
Prefijo: `!play <busqueda_o_url>`

## /preguntar
Busca palabras en tus registros privados desde este equipo.
Prefijo: `!preguntar <pregunta>`

## /privacidad
Cómo se conserva y consulta tu memoria.
Prefijo: `!privacidad `

## /probabilidades
Consulta las probabilidades de rareza del gacha.
Prefijo: `!probabilidades `

## /quejuego
Recomienda desde tus juegos por plataforma, género y estado.
Prefijo: `!quejuego [plataforma] [genero] [estado=pendiente]`

## /quevemos
Elige hasta tres títulos pendientes de tu lista.
Prefijo: `!quevemos `

## /quitar
Quita una pista pendiente de la cola.
Prefijo: `!quitar <posicion>`

## /raid
Jefe cooperativo diario por servidor con tres fases y premios colectivos.
Prefijo: `!raid [accion=ver]`

## /ranking
Muestra el ranking de jugadores con más victorias y monedas.
Prefijo: `!ranking `

## /reaccion
Envía un GIF de reacción de anime (hug, pat, slap, wave, dance, smile, cry).
Prefijo: `!reaccion [accion=hug] [usuario]`

## /reanudar
Reanuda la música pausada.
Prefijo: `!reanudar `

## /recomendar_anime
Te recomienda animes similares a uno que te guste o joyas populares.
Prefijo: `!recomendar_anime [anime_base]`

## /recordatorio
Aviso persistente en este canal dentro de N minutos.
Prefijo: `!recordatorio <minutos> <texto> [fecha]`

## /recurrente
Crea un recordatorio periódico en este canal.
Prefijo: `!recurrente <texto> [horas=24]`

## /resumen
Resume una sesión de texto autorizada o tus notas de la semana.
Prefijo: `!resumen [sesion=0]`

## /reunion
Eventos del servidor. agregar: título + detalle (fecha ISO con zona, agenda). ver, unirme: ID, 
Prefijo: `!reunion [accion=ayuda] [titulo] [detalle] [identificador=0]`

## /sala
Crea y controla una sala de video sincronizado de YouTube.
Prefijo: `!sala [accion=enlace] [url] [segundos=0]`

## /saldo
Consulta monedas, cristales y tiradas.
Prefijo: `!saldo `

## /salir
Detiene la música, limpia la cola y desconecta al bot del canal de voz.
Prefijo: `!salir `

## /saltar
Salta la canción actual.
Prefijo: `!saltar `

## /sesion
Memoria de reuniones por texto, solo de participantes que aceptan.
Prefijo: `!sesion [accion=ver] [titulo] [identificador=0]`

## /sorpresas
Configura o apaga mensajes ocasionales en un canal.
Prefijo: `!sorpresas ["ver"|"activar"|"apagar"=ver] [canal] [horas=12] ["emi"|"julie"|"ambas"=ambas] [zona=America/Mexico_City]`

## /steam
Importa biblioteca visible de Steam con SteamID64.
Prefijo: `!steam <steamid>`

## /tareas
Pendientes personales. agregar: título + detalle. estado: ID + detalle (hecho/pendiente). ver, 
Prefijo: `!tareas [accion=ayuda] [titulo] [detalle] [identificador=0]`

## /temporada
Muestra los animes más destacados en emisión durante la temporada actual.
Prefijo: `!temporada `

## /tienda
Muestra la tienda de sobres especiales y recargas usando monedas del juego.
Prefijo: `!tienda `

## /tirar
Invoca una carta con una tirada gratuita o 60 monedas.
Prefijo: `!tirar `

## /torneo
Cuadro de eliminación directa persistente.
Prefijo: `!torneo [accion=ver] [titulo] [participantes] [identificador=0] [partida=0] [ganador]`

## /trivia
Responde una pregunta de trivia sobre Anime o Juegos Indie para ganar monedas.
Prefijo: `!trivia `

## /vender
Vende una carta de tu inventario a cambio de Monedas Otaku.
Prefijo: `!vender <card_id>`

## /vincular_mal
Guarda tu nombre de usuario de MyAnimeList para consultar tu perfil rápidamente.
Prefijo: `!vincular_mal <username>`

## /votar
Vota o cambia tu voto en una encuesta.
Prefijo: `!votar <encuesta> <opcion>`

## /voz
Elige si Emi o Julie responde a tus comandos y conversaciones.
Prefijo: `!voz ["emi"|"julie"=emi]`

## /wiki
Busca artículos en Wikipedia o en Wikis de Fandom (onepiece, naruto, hollowknight, etc.).
Prefijo: `!wiki <termino> [fuente=wikipedia_es]`

## /youtube
Busca un video en YouTube y lo publica en el chat para verlo al instante.
Prefijo: `!youtube <busqueda>`
