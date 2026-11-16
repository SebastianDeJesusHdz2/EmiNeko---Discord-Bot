"""Pruebas aisladas: python -m unittest test_emineko -v"""
import json
import os
import sqlite3
import unittest
from pathlib import Path
from emi_store import Store

TEST_PATH=Path(__file__).resolve().parent/'.unit-emineko.db'
os.environ['BOT_DB_PATH']=str(TEST_PATH)
import bot

class StoreTests(unittest.TestCase):
    def setUp(self):
        self.store=Store(str(TEST_PATH))
        with self.store.connect() as db:
            for table in ('emi_items','emi_votes','emi_reminders','emi_limits','emi_protected','cards','users'):
                db.execute('DELETE FROM '+table)
    def test_private_scope_and_owner(self):
        ident=self.store.add(1,0,'memoria','dato',{'detalle':'privado'})
        self.assertEqual([],self.store.list(2,0,'memoria'))
        self.assertEqual(0,self.store.delete(ident,2))
        self.assertEqual(0,self.store.update(ident,2,{}))
        self.assertEqual(1,self.store.delete(ident,1))
    def test_votes_replace_and_close(self):
        import time
        ident=self.store.add(1,44,'encuesta','Pregunta',{'options':['a','b'],'ends':time.time()+100})
        self.store.vote(ident,8,1,44)
        self.store.vote(ident,8,2,44)
        self.assertEqual({2:1},self.store.results(ident))
        with self.assertRaises(ValueError): self.store.vote(ident,8,1,45)
        self.store.update(ident,1,{'options':['a','b'],'ends':0})
        with self.assertRaises(ValueError): self.store.vote(ident,8,1,44)
    def test_restart_reminder_and_limits(self):
        ident=self.store.remind(1,2,'prueba',100)
        self.assertEqual(0,self.store.acquire(1,'raid',60))
        restarted=Store(str(TEST_PATH))
        self.assertGreater(restarted.acquire(1,'raid',60),0)
        with restarted.connect() as db:
            self.assertEqual('prueba',db.execute('SELECT body FROM emi_reminders WHERE id=?',(ident,)).fetchone()[0])
    def card(self,rarity='N'):
        return bot.bot.db.add_or_ascend_card(1,42,'Test','Anime',rarity,'fire',100,10,10,10,'','')[0]
    def test_pack_rarity_and_deck_duplicates(self):
        first=self.card('N'); second=self.card('SSR')
        self.assertNotEqual(first,second)
        self.assertEqual('SSR',bot.bot.db.get_card(second)['rarity'])
        self.assertFalse(bot.bot.db.set_user_deck(1,[first,first])[0])
    def test_protected_card(self):
        ident=self.card()
        with self.store.connect() as db: db.execute('INSERT INTO emi_protected VALUES(?)',(ident,))
        self.assertFalse(bot.bot.db.sell_card(1,ident)[0])
        self.assertIsNotNone(bot.bot.db.get_card(ident))

class ReminderTests(unittest.IsolatedAsyncioTestCase):
    async def test_offline_reminders_and_recurrence(self):
        import tempfile
        from types import SimpleNamespace
        from unittest.mock import AsyncMock, patch
        from emineko import Emi

        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            db_path = Path(folder) / "reminders.sqlite"
            store = Store(db_path)
            overdue = store.remind(1, 2, "Aviso anterior", 100)
            repeat = store.remind(1, 2, "Recurrente", 150)
            future = store.remind(1, 2, "Más tarde", 1000)
            with store.connect() as db:
                db.execute("UPDATE emi_reminders SET repeat_seconds=100 WHERE id=?", (repeat,))
                db.execute("UPDATE emi_reminders SET attempts=5 WHERE id=?", (overdue,))
            channel = SimpleNamespace(send=AsyncMock())
            cog = object.__new__(Emi)
            cog.bot = SimpleNamespace(get_channel=lambda _: channel)
            cog.store = Store(db_path)
            cog.connected_at = 480
            with patch("emineko.time.time", return_value=480):
                for row in cog.store.due_reminders(480):
                    await cog.deliver_reminder(row)
            self.assertEqual(channel.send.await_count, 2)
            self.assertTrue(all("Recordatorio atrasado" in call.args[0] for call in channel.send.await_args_list))
            self.assertEqual([], cog.store.due_reminders(480))
            with cog.store.connect() as db:
                shipments = {r["id"]: (r["sent"], r["due"]) for r in db.execute("SELECT * FROM emi_reminders")}
            self.assertEqual(shipments, {overdue: (1, 100), repeat: (0, 550), future: (0, 1000)})
            self.assertEqual([repeat], [r["id"] for r in Store(db_path).due_reminders(550)])

    def test_retry_preserves_original_date(self):
        import tempfile

        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            store = Store(Path(folder) / "reminders.sqlite")
            store.remind(1, 2, "Prueba", 100)
            row, = store.due_reminders(120)
            store.reminder_retry(row, 120)
            self.assertEqual([], store.due_reminders(419))
            retry, = store.due_reminders(420)
            self.assertEqual(retry["due"], 100)
            self.assertEqual(retry["attempts"], 1)

    async def test_supervised_stop_exits_discord_context(self):
        import asyncio
        import tempfile
        from run_emineko import run_supervised

        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            stop_file = Path(folder) / "detener"

            class Client:
                closed = False

                async def __aenter__(self):
                    return self

                async def start(self, token):
                    stop_file.touch()
                    await asyncio.Future()

                async def __aexit__(self, *error):
                    self.closed = True

            client = Client()
            await asyncio.wait_for(run_supervised(client, "token-de-prueba", stop_file), 2)
            self.assertTrue(client.closed)


if __name__=='__main__': unittest.main()
