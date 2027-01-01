import json
from pathlib import Path

<<<<<<< HEAD
from redbot.core.bot import Red
=======
from redbot.core.errors import CogLoadError
>>>>>>> upstream-inviteblocklist/master

from .inviteblocklist import InviteBlocklist

with open(Path(__file__).parent / "info.json") as fp:
<<<<<<< HEAD
    __red_end_user_data_statement__ = json.load(fp)["end_user_data_statement"]


async def setup(bot: Red):
    cog = InviteBlocklist(bot)
    await cog.initialize()
=======
    data = json.load(fp)
    __red_end_user_data_statement__ = data["end_user_data_statement"]
    required_intents = data["required_privileged_intents"]


async def setup(bot):
    for intent, reason in required_intents.items():
        if not getattr(bot.intents, intent):
            raise CogLoadError(reason)
    cog = InviteBlocklist(bot)
>>>>>>> upstream-inviteblocklist/master
    await bot.add_cog(cog)
