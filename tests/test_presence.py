"""Inspect the initial Discord Gateway presence without opening a connection."""

import importlib.util
import json
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from tibot.config import Config
from tibot.routes import Routes


@unittest.skipUnless(importlib.util.find_spec("discord"), "discord.py is not installed")
class PresenceTests(unittest.IsolatedAsyncioTestCase):
    async def test_mobile_presence_applies_to_tibot_gateway_identifies_only(self):
        import discord
        from discord.gateway import DiscordWebSocket

        from tibot.bot import TrackerClient

        sockets = [SimpleNamespace(send_str=AsyncMock()) for _ in range(5)]
        send_identify, send_resume, send_reconnect, send_other, send_voice = (
            socket.send_str for socket in sockets
        )
        connect = AsyncMock(side_effect=sockets)
        with (
            tempfile.TemporaryDirectory() as directory,
            closing(Routes(Path(directory))) as state,
            patch.object(discord.http.HTTPClient, "ws_connect", new=connect),
            patch.object(DiscordWebSocket, "poll_event", new_callable=AsyncMock),
        ):
            tibot = TrackerClient(Config(), state, None, None, None)
            other = discord.Client(intents=discord.Intents.none())
            tibot.http.token = "test-token"
            async with tibot, other:
                gateway = await DiscordWebSocket.from_client(tibot, initial=True)
                heartbeat = {"op": DiscordWebSocket.HEARTBEAT, "d": None}
                await gateway.send_heartbeat(heartbeat)
                await DiscordWebSocket.from_client(
                    tibot, resume=True, session="test-session", sequence=12
                )
                await DiscordWebSocket.from_client(tibot, initial=True)
                await DiscordWebSocket.from_client(other, initial=True)
                voice_socket = await tibot.http.ws_connect("wss://voice.example.invalid/?v=8")

        for send in (send_identify, send_reconnect):
            payload = json.loads(send.await_args_list[0].args[0])
            self.assertEqual(payload["op"], DiscordWebSocket.IDENTIFY)
            self.assertEqual(payload["d"]["token"], "test-token")
            self.assertEqual(payload["d"]["properties"]["browser"], "Discord iOS")
            self.assertEqual(payload["d"]["properties"]["device"], "discord.py")
            presence = payload["d"]["presence"]
            activity = presence["activities"][0] if "activities" in presence else presence["game"]
            self.assertEqual(presence["status"], "online")
            self.assertEqual(activity["type"], discord.ActivityType.custom.value)
            self.assertEqual(activity["state"], "Waiting for the next Codex reset")

        self.assertEqual(json.loads(send_identify.await_args_list[1].args[0]), heartbeat)
        resumed = json.loads(send_resume.await_args.args[0])
        self.assertEqual(resumed["op"], DiscordWebSocket.RESUME)
        self.assertEqual(resumed["d"]["session_id"], "test-session")
        ordinary = json.loads(send_other.await_args.args[0])
        self.assertEqual(ordinary["d"]["properties"]["browser"], "discord.py")
        self.assertIs(voice_socket.send_str, send_voice)
