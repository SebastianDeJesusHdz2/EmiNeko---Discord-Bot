"""Dos voces para una sola aplicación de Discord."""
import logging
import random
import re
import time
from typing import Literal
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import discord
from discord.ext import commands, tasks

LOGGER = logging.getLogger(__name__)
NAMES = {"emi": "Emi", "julie": "Julie"}
COLORS = {"emi": discord.Color.from_rgb(217, 142, 187), "julie": discord.Color.from_rgb(52, 154, 121)}
LINES = {
    "emi": {
        "hello": ("H-hola… ¿te guardo un sitio?", "Hola. Qué gusto que estés aquí.", "¿Viniste a hacerme compañía? Me alegra."),
        "games": ("Podemos revisar tu biblioteca juntas. A veces el mejor plan ya está ahí.", "Si quieres, te ayudo a encontrar ese juego que dejaste pendiente."),
        "help": ("Vamos paso a paso. Abre /inicio y dime qué te gustaría hacer.", "Si te perdiste, /ayuda tiene ejemplos. Te espero aquí."),
        "thanks": ("Ay… gracias a ti por quedarte un rato.", "De nada. Me hace ilusión poder ayudarte."),
        "mood": ("Si hoy pesa un poquito, podemos ir despacio.", "Ven, hagamos una pausa. Lo demás puede esperar un momento."),
        "chat": ("Me quedo aquí contigo un rato. ¿Peli, cartas o un poco de charla?", "Iba a preguntarte lo mismo… bueno, casi. ¿Cómo te está yendo hoy?", "Si pudiera poner una canción ahora, escogería la que te haga sentir en casa."),
        "after": ("Espero que te sirva.", "Aquí lo tienes… con cuidado.", "Ya quedó. Podemos seguir cuando quieras."),
        "surprise": ("Pasaba a dejar una pregunta: ¿qué juego te gustaría volver a descubrir desde cero?", "P-perdón por asomarme. ¿Qué carta de anime merece un sitio en tu mazo?", "Si hacemos noche de cine, ¿qué película traerías? Yo llevo las palomitas.", "Reto pequeñito: describe tu día con el título de un videojuego."),
    },
    "julie": {
        "hello": ("Ya era hora. Ven, el mejor sitio lo guardé para ti.", "Hola, encanto. ¿Qué plan traes?", "Aquí estoy. Sorpréndeme."),
        "games": ("Vamos a abrir esa biblioteca. Apuesto a que tienes una joya olvidada.", "Elige algo con coop. Tengo ganas de ver quién carga al equipo."),
        "help": ("Primera pista: /inicio. Segunda: yo tengo buen gusto. Vamos.", "Pásate por /ayuda. Te muestro las opciones y tú eliges."),
        "thanks": ("Acepto el cumplido. Ahora cuéntame qué vamos a hacer.", "De nada. ¿Te quedas un rato?"),
        "mood": ("Si el día te dio guerra, hoy mando yo: agua, descanso y algo que te guste.", "Podemos bajar el ritmo. Hasta yo sé cuándo conviene tomarse un respiro."),
        "chat": ("Te escucho. Y si el plan acaba en un duelo, elijo yo la música.", "Mmm, me dio curiosidad. ¿Qué pasó después?", "Propongo algo: tú eliges el tema y yo pongo las preguntas incómodamente buenas."),
        "after": ("Listo. Pídeme otro reto.", "Ahí lo tienes, encanto.", "Una cosa menos. ¿Qué sigue?"),
        "surprise": ("Confesiones de medianoche, versión gamer: ¿qué jefe te hizo pedir ayuda?", "A ver quién se atreve: recomienda una película con solo tres palabras.", "Reto relámpago: ¿qué anime defenderías frente a todo el servidor?", "Si tuvieras que regalar un juego de tu biblioteca, ¿cuál y a quién?"),
    },
}
TOPICS = {
    "hello": {"hola", "buenas", "holi", "hey"},
    "games": {"juego", "juegos", "jugar", "biblioteca", "playnite"},
    "help": {"ayuda", "comandos", "funciona", "inicio"},
    "thanks": {"gracias", "agradezco"},
    "mood": {"triste", "cansado", "cansada", "estresado", "estresada"},
}


def selected_voice(bot, user_id):
    """Emi es la voz inicial. La preferencia pertenece al usuario."""
    cog = bot.get_cog("Personajes")
    return cog.voice(user_id) if cog else "emi"


class VoiceContext(commands.Context):
    async def send(self, content=None, **kwargs):
        """Identifica la voz sin alterar la información de cada comando."""
        if self.command and self.command.name not in {
            "voz", "hablar", "inicio", "ayuda", "elige", "dado", "tirar"
        }:
            voice = selected_voice(self.bot, self.author.id)
            embed = kwargs.get("embed")
            if embed is not None and not embed.author.name and len(embed) < 5900:
                embed = embed.copy()
                embed.set_author(name=NAMES[voice])
                kwargs["embed"] = embed
            elif isinstance(content, str) and len(content) <= 1930 and not content.startswith("```"):
                prefix = "Te cuento…" if voice == "emi" else "Va, aquí tienes."
                content = f"**{NAMES[voice]}** · {prefix}\n{content}"
        return await super().send(content, **kwargs)


class Personajes(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.store = bot.emi.store
        self.last_line = {}

    async def cog_load(self):
        with self.store.connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS emi_surprises (
                guild INTEGER PRIMARY KEY, channel INTEGER NOT NULL, hours INTEGER NOT NULL,
                voice TEXT NOT NULL, timezone TEXT NOT NULL, due REAL NOT NULL)""")
        self.surprise_loop.start()

    async def cog_unload(self):
        self.surprise_loop.cancel()

    def voice(self, user_id):
        with self.store.connect() as db:
            row = db.execute(
                "SELECT title FROM emi_items WHERE owner=? AND guild=0 AND kind='voz' ORDER BY id DESC LIMIT 1",
                (user_id,),
            ).fetchone()
        return row["title"] if row and row["title"] in NAMES else "emi"

    def say(self, voice, topic):
        variants = LINES[voice][topic]
        key = (voice, topic)
        previous = self.last_line.get(key)
        line = random.choice([line for line in variants if line != previous] or variants)
        self.last_line[key] = line
        return f"**{NAMES[voice]}** · {line}"

    def conversation(self, voice, message):
        words = set(re.findall(r"[^\W\d_]+", message.casefold()))
        topic = next((k for k, terms in TOPICS.items() if words & terms), "chat")
        return self.say(voice, topic)

    @commands.hybrid_command(name="voz", description="Elige si Emi o Julie responde a tus comandos y conversaciones.")
    async def voz(self, ctx, personaje: Literal["emi", "julie"] = "emi"):
        with self.store.connect() as db:
            db.execute("DELETE FROM emi_items WHERE owner=? AND guild=0 AND kind='voz'", (ctx.author.id,))
            db.execute(
                "INSERT INTO emi_items(owner,guild,kind,title,data,created) VALUES(?,0,'voz',?,'{}',?)",
                (ctx.author.id, personaje, time.time()),
            )
        reply = "S-soy Emi. Si necesitas algo, estoy aquí." if personaje == "emi" else "Julie al habla. Tú pon el plan y yo le pongo chispa."
        await ctx.send(f"**{NAMES[personaje]}** · {reply}", ephemeral=True)

    @commands.hybrid_command(name="hablar", description="Charla con Emi o Julie por texto sin usar servicios de IA.")
    @commands.cooldown(1, 5, commands.BucketType.user)
    async def hablar(self, ctx, *, mensaje: str = "hola"):
        await ctx.send(self.conversation(self.voice(ctx.author.id), mensaje), ephemeral=True)

    @commands.hybrid_command(name="elige", description="Elige al azar entre opciones separadas por |.")
    async def elige(self, ctx, *, opciones: str):
        choices = [value.strip() for value in opciones.split("|") if value.strip()]
        if not 2 <= len(choices) <= 20 or any(len(value) > 120 for value in choices):
            await ctx.send("Escribe de 2 a 20 opciones, con hasta 120 caracteres cada una. Ejemplo: `Terraria | Genshin`.", ephemeral=True)
            return
        voice = self.voice(ctx.author.id)
        chosen = discord.utils.escape_markdown(random.choice(choices))
        lead = "Creo que me quedo con" if voice == "emi" else "Ya decidí. Nos vamos con"
        await ctx.send(f"**{NAMES[voice]}** · {lead} **{chosen}**.", allowed_mentions=discord.AllowedMentions.none())

    @commands.hybrid_command(name="dado", description="Tira un dado de 2 a 1,000 caras.")
    async def dado(self, ctx, caras: int = 6):
        if not 2 <= caras <= 1000:
            await ctx.send("Elige entre 2 y 1,000 caras.", ephemeral=True)
            return
        voice = self.voice(ctx.author.id)
        intro = "A ver qué sale…" if voice == "emi" else "Suerte, encanto."
        await ctx.send(f"🎲 **{NAMES[voice]}** · {intro} **{random.randint(1, caras)}** de {caras}.")

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot or message.webhook_id or not message.content or self.bot.user is None:
            return
        bot_id = self.bot.user.id
        mentioned = re.match(rf"^<@!?{bot_id}>", message.content) is not None
        if message.guild and not mentioned:
            return
        context = await self.bot.get_context(message)
        if context.valid or self.store.acquire(message.author.id, "charla", 15):
            return
        content = re.sub(rf"^<@!?{bot_id}>", "", message.content).strip()
        voice = self.voice(message.author.id)
        try:
            await message.reply(self.conversation(voice, content or "hola"),
                                mention_author=False, allowed_mentions=discord.AllowedMentions.none())
        except discord.HTTPException:
            LOGGER.debug("No se pudo responder a una mención o mensaje directo")

    @commands.hybrid_command(name="sorpresas", description="Configura o apaga mensajes ocasionales en un canal.")
    @commands.guild_only()
    @commands.has_guild_permissions(manage_guild=True)
    async def sorpresas(self, ctx, accion: Literal["ver", "activar", "apagar"] = "ver",
                        canal: discord.TextChannel | None = None, horas: int = 12,
                        personaje: Literal["emi", "julie", "ambas"] = "ambas",
                        zona: str = "America/Mexico_City"):
        with self.store.connect() as db:
            row = db.execute("SELECT * FROM emi_surprises WHERE guild=?", (ctx.guild.id,)).fetchone()
            if accion == "apagar":
                db.execute("DELETE FROM emi_surprises WHERE guild=?", (ctx.guild.id,))
                reply = "Las sorpresas del servidor quedaron apagadas."
            elif accion == "ver":
                reply = (f"Sorpresas en <#{row['channel']}>. Frecuencia aproximada de {row['hours']} horas. "
                         f"Voz: {row['voice']}. Horario de 9:00 a 21:00 en {row['timezone']}."
                         if row else "Las sorpresas están apagadas. Elige un canal con /sorpresas accion:activar.")
            else:
                if not 4 <= horas <= 168 or not canal or canal.guild.id != ctx.guild.id:
                    raise commands.BadArgument("Elige un canal de texto del servidor y un intervalo de 4 a 168 horas.")
                try:
                    ZoneInfo(zona)
                except (ZoneInfoNotFoundError, ValueError):
                    raise commands.BadArgument("Usa una zona como America/Mexico_City.") from None
                permissions = canal.permissions_for(ctx.guild.me)
                if not permissions.view_channel or not permissions.send_messages:
                    raise commands.BadArgument("Necesito permiso para ver y escribir en ese canal.")
                db.execute("INSERT OR REPLACE INTO emi_surprises VALUES(?,?,?,?,?,?)",
                           (ctx.guild.id, canal.id, horas, personaje, zona, self.next_time(horas)))
                reply = f"Sorpresas activadas en {canal.mention}. El primer mensaje llegará dentro del horario de 9:00 a 21:00."
        await ctx.send(reply, ephemeral=True)

    @staticmethod
    def next_time(hours):
        return time.time() + hours * 3600 * random.uniform(1, 1.35)

    @tasks.loop(minutes=2)
    async def surprise_loop(self):
        from datetime import datetime
        with self.store.connect() as db:
            rows = db.execute("SELECT * FROM emi_surprises WHERE due<=?", (time.time(),)).fetchall()
        for row in rows:
            if not 9 <= datetime.now(ZoneInfo(row["timezone"])).hour < 21:
                continue
            channel = self.bot.get_channel(row["channel"])
            voice = random.choice(tuple(NAMES)) if row["voice"] == "ambas" else row["voice"]
            with self.store.connect() as db:
                updated = db.execute(
                    "UPDATE emi_surprises SET due=? WHERE guild=? AND channel=? AND due=?",
                    (self.next_time(row["hours"]), row["guild"], row["channel"], row["due"]),
                )
                if not updated.rowcount:
                    continue
            if isinstance(channel, discord.TextChannel) and channel.guild.id == row["guild"]:
                try:
                    await channel.send(self.say(voice, "surprise"),
                                       allowed_mentions=discord.AllowedMentions.none())
                except discord.HTTPException:
                    LOGGER.warning("No se pudo publicar una sorpresa en el canal configurado")

    @surprise_loop.before_loop
    async def wait_until_ready(self):
        await self.bot.wait_until_ready()


async def setup(bot):
    await bot.add_cog(Personajes(bot))
