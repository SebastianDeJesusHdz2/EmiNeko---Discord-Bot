import argparse
import asyncio
from pathlib import Path
import logging
from logging.handlers import RotatingFileHandler
from dotenv import load_dotenv
from emi_runtime import instance_lock,backup,ROOT
import os

async def run_supervised(client, token, stop_file):
    """Close Discord cleanly when the Windows watcher requests a stop."""
    async def wait_for_stop():
        while not stop_file.exists():
            await asyncio.sleep(0.25)

    async with client:
        connection = asyncio.create_task(client.start(token))
        stop = asyncio.create_task(wait_for_stop())
        try:
            done, _ = await asyncio.wait((connection, stop), return_when=asyncio.FIRST_COMPLETED)
            if connection in done:
                await connection
            else:
                logging.getLogger(__name__).info("Discord se cerró. Deteniendo EmiNeko.")
        finally:
            stop.cancel()
            connection.cancel()
            await asyncio.gather(stop, connection, return_exceptions=True)


def main():
    parser = argparse.ArgumentParser(description="Inicia EmiNeko.")
    parser.add_argument("--stop-file", type=Path, help="Señal de cierre del supervisor de Windows")
    args = parser.parse_args()
    load_dotenv(ROOT/'.env')
    os.chdir(ROOT)
    with instance_lock():
        backup(os.getenv('BOT_DB_PATH','otakubot_data.db'))
        logs=ROOT/'logs';logs.mkdir(exist_ok=True)
        handler=RotatingFileHandler(logs/'emineko.log',maxBytes=2_000_000,backupCount=3,encoding='utf-8')
        handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(name)s %(message)s'))
        import bot
        logging.getLogger().addHandler(handler)
        if not bot.DISCORD_TOKEN or bot.DISCORD_TOKEN in ('TU_TOKEN_DE_DISCORD_AQUI','PEGA_TU_TOKEN_AQUI'):
            raise SystemExit('Configura DISCORD_TOKEN en .env. Consulta PASO_A_PASO.md.')
        if args.stop_file is None:
            bot.bot.run(bot.DISCORD_TOKEN)
        else:
            asyncio.run(run_supervised(bot.bot, bot.DISCORD_TOKEN, args.stop_file))
if __name__=='__main__':
    try: main()
    except RuntimeError as exc: raise SystemExit(str(exc))
