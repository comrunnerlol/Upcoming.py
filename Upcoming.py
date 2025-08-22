import discord
from discord.ext import commands
import asyncio
import random
import time
import platform
import psutil
import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from datetime import datetime
import sys
from io import StringIO
import logging
import os
from collections import deque
import aiohttp
import re
import hashlib
import signal
from concurrent.futures import CancelledError
import json
import uuid
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import subprocess

class BotConfig:
    """Configuration settings for the XoBot."""
    PREFIX = "sudo "
    TARGET_USER_ID = 987654321098765432  # Replace with target user's Discord ID
    SPAM_INTERVAL = 0.2
    AUTO_REPLY_COOLDOWN = 3
    REACTION_EMOJIS = ["🔪"]
    USE_RICH_UI = True
    MAX_LOGS = 5
    MAX_LOG_LENGTH = 100
    MAX_CONCURRENT_TASKS = 10
    MAX_CONCURRENT_HTTP = 5
    SESSION_TIMEOUT = 10
    TASK_TIMEOUT = 10
    PROXY_LIST = []
    USER_AGENTS = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0.3 Safari/605.1.15",
        "Mozilla/5.0 (X11; Linux x86_64; rv:89.0) Gecko/20100101 Firefox/89.0",
    ]
    AUTO_REPLY_MESSAGES = [
        "no",
    ]
    INSULT_MESSAGES = [
        "# Join discord.gg/flurry",
    ]
    ASCII_INSULTS = [
        """```diff
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
- 10101001010101001001010010111010001001001101010101010000101011010011001010101101001111110001
``` # You're a pathetic script kiddie who can't even hack a calculator.""",
    ]
    MASSIVE_LINED_INSULTS = [
        """# You're a fucking disgrace to the internet, you clueless fuck.
# Your skills are so pathetic, even a toddler could outcode you.
# Every time you touch a keyboard, a server crashes in shame.
# Your brain's a lagging piece of shit that can't process jack.
# You think you're a hacker? You're a goddamn joke, asshole.
# Your code's so bad, it makes open-source devs weep blood.
# You're the kind of moron who'd click a phishing link twice.
# Your security's weaker than a condom made of tissue paper.
# Get your dumb ass off Discord, you embarrassing prick.
# Your life's a 404 error, nobody gives a shit about you.
# You’re a walking clusterfuck of stupidity and failure.
# Your firewall’s a welcome mat for every script kiddie.
# Even your VPN leaks more than a broken sewer pipe.
# You’re so useless, bots ignore you out of pity.
# Your tech knowledge is a relic from the dial-up days.
# Go jerk off to your shitty code, you worthless fuck.
# You’re a noob who’d trip over a CAT5 cable and cry.
# Your encryption’s a fucking crayon drawing, dipshit.
# Nobody respects you, you irrelevant piece of trash.
# Log off and stay off, you miserable cunt.""",
    ]
    WANTED_MESSAGE = "-# This user is under surveillance by the Federal Bureau of Investigation. They are the subject of a criminal investigation according to 18 U.S.C § 2332b and 18 U.S.C § 1751 effective Forever. [Learn more](https://www.fbi.gov/404)"
    MENU_PAGES = [
        f"""```css
┌──(xobot㉿discord)-[~]
└─$ help
XoBot Commands (Page 1/9):
  sudo ping            - Test bot response
  sudo spam [user_id]  - Spam insults in channel
  sudo spamall         - Spam all channels
  sudo raid <guild_id> - Raid a server
  sudo spamfast        - Fast spam (0.1s)
  sudo spamslow        - Slow spam (0.5s)
  sudo stop            - Stop spamming/raiding
  sudo setemoji <emoji>- Set reaction emoji
  sudo togglereact     - Toggle self-reactions
Use 'sudo next' to view next page
Coded By XoCain
```""",
        f"""```css
┌──(xobot㉿discord)-[~]
└─$ help
XoBot Commands (Page 2/9):
  sudo pingall         - Ping 5 random members
  sudo setstatus <status> - Set playing status
  sudo insultgen       - Generate insult
  sudo clear <count>   - Delete bot messages
  sudo togglereply     - Toggle auto-replies
  sudo setreplytarget <id> - Set auto-reply target
  sudo setautoreact <id> [emojis...] - Add auto-reaction emojis
  sudo removeautoreact <id> - Remove auto-reaction
Use 'sudo next' or 'sudo back' to navigate
Coded By XoCain
```""",
        f"""```css
┌──(xobot㉿discord)-[~]
└─$ help
XoBot Commands (Page 3/9):
  sudo toggleautoreact - Toggle auto-reactions
  sudo togglereplyref - Toggle reply referencing
  sudo togglefont     - Toggle font conversion
  sudo fontchannel <add/remove> [channel_id] - Manage font channels
  sudo toggleredbox   - Toggle red box conversion
  sudo redboxchannel <add/remove> [channel_id] - Manage red box channels
  sudo togglebold     - Toggle bold conversion
  sudo boldchannel <add/remove> [channel_id] - Manage bold channels
Use 'sudo next' or 'sudo back' to navigate
Coded By XoCain
```""",
        f"""```css
┌──(xobot㉿discord)-[~]
└─$ help
XoBot Commands (Page 4/9):
  sudo togglewanted   - Toggle FBI message
  sudo wantedchannel <add/remove> [channel_id] - Manage FBI channels
  sudo afkcheck <user_id> - Countdown and insult
  sudo afk            - Toggle AFK mode
  sudo lookupuser <username> - Lookup username
  sudo lookupemail <email> - Lookup email
  sudo lookupphone <phone> - Lookup phone
  sudo lookupimei <imei> - Lookup IMEI
  sudo debug <message> - Debug conversions
  sudo inviteandspam  - Dual spam in groups
Use 'sudo next' or 'sudo back' to navigate
Coded By XoCain
```""",
        f"""```css
┌──(xobot㉿discord)-[~]
└─$ help
XoBot Commands (Page 5/9):
  sudo dataleak <type> <query> - Check for data leaks
  sudo nick <nickname> - Change nickname
  sudo massnick <nickname> - Change all members' nicknames
  sudo ban <user_id> - Ban a user
  sudo kick <user_id> - Kick a user
  sudo mute <user_id> - Mute a user
  sudo unmute <user_id> - Unmute a user
  sudo slowmode <seconds> - Set channel slowmode
  sudo lockchannel    - Lock current channel
  sudo unlockchannel  - Unlock current channel
Use 'sudo back' to navigate
Coded By XoCain
```""",
        f"""```css
┌──(xobot㉿discord)-[~]
└─$ help
XoBot Commands (Page 6/9):
  sudo channelcreate <name> - Create a text channel
  sudo channeldelete <channel_id> - Delete a channel
  sudo rolecreate <name> - Create a role
  sudo roledelete <role_id> - Delete a role
  sudo massrole <role_id> - Assign role to all
  sudo purge <count> - Purge messages
  sudo embed <title> <description> - Send embed
  sudo dm <user_id> <message> - DM a user
  sudo massdm <message> - DM all members
  sudo serverinfo     - Show server info
Use 'sudo back' to navigate
Coded By XoCain
```""",
        f"""```css
┌──(xobot㉿discord)-[~]
└─$ help
XoBot Commands (Page 7/9):
  sudo userinfo <user_id> - Show user info
  sudo avatar <user_id> - Get user avatar
  sudo banner <user_id> - Get user banner
  sudo activity <user_id> - Get user activity
  sudo roles          - List server roles
  sudo channels       - List server channels
  sudo invites        - List server invites
  sudo bans           - List server bans
  sudo nuke           - Nuke current channel
  sudo webhook <url>  - Send message via webhook
Use 'sudo back' to navigate
Coded By XoCain
```""",
        f"""```css
┌──(xobot㉿discord)-[~]
└─$ help
XoBot Commands (Page 8/9):
  sudo pin <message_id> - Pin a message
  sudo unpin <message_id> - Unpin a message
  sudo react <message_id> <emoji> - React to message
  sudo unreact <message_id> <emoji> - Remove reaction
  sudo thread <name> - Create a thread
  sudo lockthread     - Lock current thread
  sudo unlockthread   - Unlock current thread
  sudo stats          - Show bot stats
  sudo restart        - Restart bot
  sudo shutdown       - Shutdown bot
Use 'sudo back' to navigate
Coded By XoCain
```""",
        f"""```css
┌──(xobot㉿discord)-[~]
└─$ help
XoBot Commands (Page 9/9):
  sudo getfucked      - Unleash insult barrage
Use 'sudo back' to navigate
Coded By XoCain
```""",
    ]
    LEAKCHECK_API_KEY = "4344cd645b6e6cc2559c1a92017d9bfa12e4e4b1"
    LEAKCHECK_BASE_URL = "https://leakcheck.io/api/v2/query/"
    SNUSBASE_API_KEY = "sbmeovhou6ecsn9fd9wcwnwwvsvwnc"
    SNUSBASE_ENDPOINT = "https://api.snusbase.com/data/search"
    MAX_BOTS = 50  # Maximum number of bot instances

class RichUI:
    """Manages a minimal console UI with optimized logging."""
    def __init__(self, bot_id=None):
        self.console = Console()
        self.current_logs = deque(maxlen=BotConfig.MAX_LOGS)
        self._rendering = False
        self.update_interval = 0.5
        self.bot_id = bot_id or "MAIN"

    async def log(self, message, level="INFO"):
        if not BotConfig.USE_RICH_UI:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] [{level}] [{self.bot_id}] {message}")
            return
        if len(message) > BotConfig.MAX_LOG_LENGTH:
            message = message[:BotConfig.MAX_LOG_LENGTH - 3] + "..."
        styled_message = Text(f"[{datetime.now().strftime('%H:%M:%S')}] {level}: [{self.bot_id}] {message}")
        styled_message.stylize("red" if level == "ERROR" else "yellow" if level == "WARNING" else "cyan")
        self.current_logs.append(styled_message)
        if not self._rendering:
            asyncio.create_task(self._render_ui())

    async def _render_ui(self):
        if self._rendering or not BotConfig.USE_RICH_UI:
            return
        self._rendering = True
        try:
            log_table = Table(show_header=False, box=box.MINIMAL, expand=True)
            log_table.add_column("Log", style="cyan")
            for log in self.current_logs:
                log_table.add_row(log)
            self.console.print(Panel(log_table, title=f"XoBot Log [{self.bot_id}]", border_style="blue", title_align="left"))
            await asyncio.sleep(self.update_interval)
        except Exception as e:
            print(f"UI rendering error [{self.bot_id}]: {str(e)}")
        finally:
            self._rendering = False

class PrintRedirector:
    """Redirects stdout to the UI logger."""
    def __init__(self, ui):
        self.ui = ui
        self.buffer = StringIO()

    def write(self, text):
        if text.strip():
            self.buffer.write(text)
            asyncio.run_coroutine_threadsafe(self.ui.log(self.buffer.getvalue().strip()), asyncio.get_event_loop())
            self.buffer = StringIO()

    def flush(self):
        pass

class OSINT:
    """Handles OSINT lookups with Mr.Holmes-inspired functionality."""
    SITES = {
        "GitHub": "https://github.com/{}",
        "X": "https://x.com/{}",
        "Instagram": "https://www.instagram.com/{}",
        "LinkedIn": "https://www.linkedin.com/in/{}",
        "Reddit": "https://www.reddit.com/user/{}",
        "TikTok": "https://www.tiktok.com/@{}",
        "Facebook": "https://www.facebook.com/{}",
        "Snapchat": "https://www.snapchat.com/add/{}",
        "YouTube": "https://www.youtube.com/@{}",
        "Pinterest": "https://www.pinterest.com/{}",
        "Twitch": "https://www.twitch.tv/{}",
        "SoundCloud": "https://soundcloud.com/{}",
        "Patreon": "https://www.patreon.com/{}",
        "Medium": "https://medium.com/@{}",
    }

    def __init__(self, ui):
        self.ui = ui
        self.semaphore = asyncio.Semaphore(BotConfig.MAX_CONCURRENT_HTTP)
        self.sessions = set()

    async def _create_session(self):
        proxy = random.choice(BotConfig.PROXY_LIST) if BotConfig.PROXY_LIST else None
        headers = {"User-Agent": random.choice(BotConfig.USER_AGENTS)}
        connector = aiohttp.TCPConnector(limit=BotConfig.MAX_CONCURRENT_HTTP, force_close=True)
        session = aiohttp.ClientSession(
            connector=connector,
            connector_owner=True,
            timeout=aiohttp.ClientTimeout(total=BotConfig.SESSION_TIMEOUT),
            headers=headers
        )
        self.sessions.add(session)
        await self.ui.log(f"OSINT session created with proxy {proxy or 'none'}", "INFO")
        return session, proxy

    async def close_all_sessions(self):
        for session in list(self.sessions):
            if not session.closed:
                await session.close()
                await self.ui.log(f"Closed session {id(session)}", "INFO")
        self.sessions.clear()
        await self.ui.log("All OSINT sessions closed", "INFO")

    async def _make_request(self, session, url, retries=3):
        async with self.semaphore:
            for attempt in range(retries):
                try:
                    async with session.get(url, timeout=5) as response:
                        if response.status == 200:
                            await self.ui.log(f"Request to {url} completed (attempt {attempt + 1}/{retries})", "INFO")
                            text = await response.text()
                            await self.ui.log(f"Response content: {text[:50]}... (truncated)", "DEBUG")
                            return response
                        else:
                            await self.ui.log(f"Request to {url} failed with status {response.status} (attempt {attempt + 1}/{retries})", "WARNING")
                            if attempt < retries - 1:
                                await asyncio.sleep(1 * (attempt + 1))
                            else:
                                return None
                except (aiohttp.ServerDisconnectedError, aiohttp.ClientConnectionError, aiohttp.ClientError, asyncio.TimeoutError) as e:
                    await self.ui.log(f"Request to {url} failed: {str(e)} (attempt {attempt + 1}/{retries})", "WARNING")
                    if attempt < retries - 1:
                        await asyncio.sleep(1 * (attempt + 1))
                    else:
                        return None
        return None

    async def check_username(self, username, ctx):
        self.is_command_response = True
        try:
            await ctx.send(f"```css\nScanning username '{username}' across social media platforms...\n```")
            session, proxy = await self._create_session()
            try:
                results = []
                tasks = [
                    (site, asyncio.wait_for(
                        self._make_request(session, url_template.format(username)),
                        timeout=BotConfig.TASK_TIMEOUT
                    ))
                    for site, url_template in self.SITES.items()
                ]
                responses = await asyncio.gather(*[task for _, task in tasks], return_exceptions=True)
                for (site, _), response in zip(tasks, responses):
                    if isinstance(response, aiohttp.ClientResponse) and response.status in (200, 429):
                        results.append(f"{site}: {response.url}")
                        await self.ui.log(f"Username {username} found on {site}", "INFO")
                    elif response is None or isinstance(response, Exception):
                        await self.ui.log(f"Username {username} not found or failed on {site}: {str(response) if isinstance(response, Exception) else 'No response'}", "INFO")
                if results:
                    result_text = "\n".join(results)
                    await ctx.send(f"```css\nSocial Media Presence for '{username}'\n{result_text}\n```")
                else:
                    await ctx.send(f"```css\nNo online presence found for username '{username}'.\n```")
                return results
            finally:
                if not session.closed:
                    await session.close()
                    await self.ui.log(f"Closed session for username lookup {id(session)}", "INFO")
        finally:
            self.is_command_response = False
            await self.ui.log("Lookupuser command executed", "INFO")

    async def check_email(self, email, ctx):
        self.is_command_response = True
        try:
            await ctx.send("```css\nProcessing email lookup...\n```")
            session, proxy = await self._create_session()
            try:
                results = []
                email_hash = hashlib.md5(email.lower().encode()).hexdigest()
                gravatar_url = f"https://www.gravatar.com/avatar/{email_hash}"
                try:
                    response = await asyncio.wait_for(
                        self._make_request(session, gravatar_url),
                        timeout=BotConfig.TASK_TIMEOUT
                    )
                    if response and response.status == 200:
                        results.append(f"Gravatar: {gravatar_url}")
                        await self.ui.log(f"Email {email} found on Gravatar", "INFO")
                    else:
                        await self.ui.log(f"Gravatar check for {email} failed: {response.status if response else 'No response'}", "WARNING")
                except asyncio.TimeoutError:
                    await self.ui.log(f"Gravatar check for {email} timed out", "WARNING")
                results.append(f"Check HaveIBeenPwned: https://haveibeenpwned.com/account/{email}")
                result_text = "\n".join(results)
                await ctx.send(f"```css\nEmail Lookup Results for {email}\n{result_text}\n```")
                return results
            finally:
                if not session.closed:
                    await session.close()
                    await self.ui.log(f"Closed session for email lookup {id(session)}", "INFO")
        finally:
            self.is_command_response = False
            await self.ui.log("Lookupemail command executed", "INFO")

    async def check_phone(self, phone, ctx):
        self.is_command_response = True
        try:
            await ctx.send("```css\nProcessing phone lookup...\n```")
            phone = re.sub(r'[^0-9]', '', phone)
            if not phone or len(phone) < 10:
                await ctx.send("```css\nInvalid phone number\n```")
                return
            session, proxy = await self._create_session()
            try:
                results = []
                carrier_db = {
                    "1234567890": "Verizon",
                    "0987654321": "AT&T",
                }
                carrier = carrier_db.get(phone, "Unknown carrier")
                results.append(f"Carrier (mock): {carrier}")
                await self.ui.log(f"Phone {phone} carrier lookup: {carrier}", "INFO")
                result_text = "\n".join(results)
                await ctx.send(f"```css\nPhone Lookup Results for {phone}\n{result_text}\n```")
                return results
            finally:
                if not session.closed:
                    await session.close()
                    await self.ui.log(f"Closed session for phone lookup {id(session)}", "INFO")
        finally:
            self.is_command_response = False
            await self.ui.log("Lookupphone command executed", "INFO")

    async def check_imei(self, imei, ctx):
        self.is_command_response = True
        try:
            if not re.match(r'^\d{15}$', imei):
                await ctx.send("```css\nInvalid IMEI format\n```")
                return
            digits = [int(d) for d in imei]
            check_digit = digits[-1]
            sum_digits = sum(digits[i] if i % 2 == 0 else (digits[i] * 2) // 10 + (digits[i] * 2) % 10 for i in range(14))
            calculated_check = (10 - (sum_digits % 10)) % 10
            if calculated_check != check_digit:
                await ctx.send("```css\nInvalid IMEI: Check digit mismatch\n```")
                return
            tac = imei[:8]
            tac_database = {
                "35693803": "Apple iPhone 14",
                "49015420": "Samsung Galaxy S23",
                "01389600": "Google Pixel 7",
            }
            result = f"IMEI Valid. Device: {tac_database.get(tac, 'Unknown device')} (TAC: {tac})"
            await ctx.send(f"```css\n{result}\n```")
            return result
        finally:
            self.is_command_response = False
            await self.ui.log("Lookupimei command executed", "INFO")

    async def check_dataleak(self, query_type, query, ctx):
        self.is_command_response = True
        try:
            # Validate query and query_type
            if not query or not query.strip():
                await ctx.send("```css\nError: Query cannot be empty.\n```")
                await self.ui.log("Dataleak failed: Empty query", "ERROR")
                return

            valid_types = ['email', 'username', 'ip', 'hash']
            if query_type.lower() not in valid_types:
                await ctx.send(f"```css\nInvalid query type. Use one of: {', '.join(valid_types)}\n```")
                await self.ui.log(f"Invalid query type: {query_type}", "ERROR")
                return

            await ctx.send(f"```css\nChecking data leak for {query_type}: {query}...\n```")
            session, proxy = await self._create_session()
            results = []
            seen_leaks = set()  # To deduplicate LeakCheck results

            try:
                # LeakCheck API (uses GET)
                leakcheck_url = f"{BotConfig.LEAKCHECK_BASE_URL}{query_type}?key={BotConfig.LEAKCHECK_API_KEY}&value={query}"
                leakcheck_response = await self._make_request(session, leakcheck_url, retries=3)
                if leakcheck_response:
                    try:
                        data = await leakcheck_response.json()
                        await self.ui.log(f"LeakCheck response: {str(data)[:100]}... (truncated)", "DEBUG")
                        if data.get('success', False):
                            for leak in data.get('result', []):
                                source = leak.get('name', 'Unknown')
                                date = leak.get('breach_date', 'No date')
                                # Deduplicate based on source and date
                                leak_key = (source, date)
                                if leak_key not in seen_leaks:
                                    seen_leaks.add(leak_key)
                                    results.append(f"LeakCheck: {source} - {date}")
                            await self.ui.log(f"LeakCheck found {len(seen_leaks)} unique results for {query_type}: {query}", "INFO")
                        else:
                            error_msg = data.get('error', 'Unknown error')
                            await self.ui.log(f"LeakCheck failed for {query_type}: {query} - {error_msg}", "ERROR")
                            results.append(f"LeakCheck: Error - {error_msg}")
                    except aiohttp.ContentTypeError:
                        await self.ui.log(f"LeakCheck response for {query_type}: {query} is not JSON", "ERROR")
                        results.append("LeakCheck: Invalid response format")
                else:
                    await self.ui.log(f"LeakCheck request failed for {query_type}: {query}", "ERROR")
                    results.append("LeakCheck: No response or failed request")

                # Snusbase API (uses POST)
                snusbase_payload = {
                    "terms": [query],
                    "type": query_type,
                    "key": BotConfig.SNUSBASE_API_KEY
                }
                async with self.semaphore:
                    for attempt in range(3):
                        try:
                            async with session.post(
                                BotConfig.SNUSBASE_ENDPOINT,
                                json=snusbase_payload,
                                timeout=5,
                                headers={"Content-Type": "application/json"}
                            ) as response:
                                if response.status == 200:
                                    data = await response.json()
                                    await self.ui.log(f"Snusbase response: {str(data)[:100]}... (truncated)", "DEBUG")
                                    if data.get('success', False):
                                        for source, entries in data.get('results', {}).items():
                                            for entry in entries:
                                                data_field = entry.get('data', 'No data')
                                                results.append(f"Snusbase: {source} - {data_field}")
                                        await self.ui.log(f"Snusbase found {len(data.get('results', {}))} results for {query_type}: {query}", "INFO")
                                    else:
                                        error_msg = data.get('message', 'Unknown error')
                                        await self.ui.log(f"Snusbase failed for {query_type}: {query} - {error_msg}", "ERROR")
                                        results.append(f"Snusbase: Error - {error_msg}")
                                    break
                                elif response.status == 429:
                                    retry_after = float(response.headers.get("Retry-After", 1))
                                    await self.ui.log(f"Snusbase rate limited, retrying after {retry_after}s (attempt {attempt + 1}/3)", "WARNING")
                                    await asyncio.sleep(retry_after)
                                else:
                                    await self.ui.log(f"Snusbase request failed with status {response.status} (attempt {attempt + 1}/3)", "ERROR")
                                    if attempt == 2:
                                        results.append(f"Snusbase: Failed with status {response.status}")
                        except (aiohttp.ServerDisconnectedError, aiohttp.ClientConnectionError, aiohttp.ClientError, asyncio.TimeoutError) as e:
                            await self.ui.log(f"Snusbase request error: {str(e)} (attempt {attempt + 1}/3)", "ERROR")
                            if attempt == 2:
                                results.append(f"Snusbase: Error - {str(e)}")
                            await asyncio.sleep(1 * (attempt + 1))

                # Send results
                if results:
                    result_text = "\n".join(results[:10])
                    await ctx.send(f"```css\nData Leak Results for {query_type}: {query}\n{result_text}\n```")
                else:
                    await ctx.send(f"```css\nNo leaks found for {query_type}: {query}\n```")
                return results

            finally:
                if not session.closed:
                    await session.close()
                    await self.ui.log(f"Closed session for dataleak {id(session)}", "INFO")
        except Exception as e:
            await ctx.send(f"```css\nError checking data leak: {str(e)}\n```")
            await self.ui.log(f"Dataleak error for {query_type}: {query} - {str(e)}", "ERROR")
        finally:
            self.is_command_response = False
            await self.ui.log(f"Dataleak command executed for {query_type}: {query}", "INFO")

class AltClient(discord.Client):
    """Separate client for the alt account."""
    def __init__(self, main_bot, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.main_bot = main_bot
        self.spamming = False

    async def on_ready(self):
        await self.main_bot.ui.log(f"Alt account logged in as {self.user}", "INFO")

class XoBot:
    """Main bot class for handling Discord interactions."""
    def __init__(self, token, bot_id=None):
        self.bot = commands.Bot(command_prefix=BotConfig.PREFIX, self_bot=True, help_command=None)
        self.ui = RichUI(bot_id=bot_id or hashlib.md5(token.encode()).hexdigest()[:8])
        self.osint = OSINT(self.ui)
        if BotConfig.USE_RICH_UI:
            sys.stdout = PrintRedirector(self.ui)
        self.spamming = False
        self.alt_client = None
        self.alt_token = None
        self.spamall_active = False
        self.raiding = False
        self.raid_guild_id = None
        self.random_reactions = True
        self.spam_interval = BotConfig.SPAM_INTERVAL
        self.auto_reply_enabled = True
        self.auto_reply_reference = False
        self.autoreact_enabled = False
        self.autoreact_targets = set()
        self.autoreact_emojis = {}
        self.last_auto_reply_time = 0
        self.auto_reply_cooldown = BotConfig.AUTO_REPLY_COOLDOWN
        self.font_conversion_enabled = False
        self.font_conversion_channels = set()
        self.red_box_enabled = False
        self.red_box_channels = set()
        self.bold_enabled = False
        self.bold_channels = set()
        self.wanted_enabled = False
        self.wanted_channels = set()
        self.afk_status = False
        self.afk_start_time = None
        self.afk_cooldowns = {}
        self.is_command_response = False
        self.ascii_insult_queue = []
        self.menu_messages = {}
        self.token = token
        self._setup_logging()
        self._register_events()
        self._register_commands()
        self._setup_signal_handlers()

    def _setup_logging(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s [%(levelname)s] [%(name)s] %(message)s',
            datefmt='%H:%M:%S',
            handlers=[logging.StreamHandler()]
        )

    def _setup_signal_handlers(self):
        def handle_shutdown():
            asyncio.create_task(self.osint.close_all_sessions())
            if self.alt_client and not self.alt_client.is_closed():
                self.alt_client.close()
            tasks = [t for t in asyncio.all_tasks() if t is not asyncio.current_task()]
            for task in tasks:
                task.cancel()
            asyncio.get_event_loop().stop()
            asyncio.get_event_loop().run_until_complete(asyncio.get_event_loop().shutdown_asyncgens())
            sys.exit(0)

        for sig in (signal.SIGINT, signal.SIGTERM):
            signal.signal(sig, lambda signum, frame: handle_shutdown())

    async def _handle_rate_limit(self, exception, operation, channel_id, max_retries=3):
        if hasattr(exception, 'retry_after'):
            for attempt in range(max_retries):
                await self.ui.log(f"{operation} rate limited, retrying after {exception.retry_after} seconds (attempt {attempt + 1}/{max_retries})", "WARNING")
                await asyncio.sleep(exception.retry_after)
                return True
            await self.ui.log(f"{operation} failed after {max_retries} retries in channel {channel_id}", "ERROR")
            return False
        await self.ui.log(f"{operation} failed with no retry_after in channel {channel_id}: {str(exception)}", "ERROR")
        return False

    def _convert_to_fancy_font(self, text):
        bold_map = {
            'a': '𝐚', 'b': '𝐛', 'c': '𝐜', 'd': '𝐝', 'e': '𝐞', 'f': '𝐟', 'g': '𝐠', 'h': '𝐡', 'i': '𝐢', 'j': '𝐣',
            'k': '𝐀', 'l': '𝐥', 'm': '𝐦', 'n': '𝐧', 'o': '𝐨', 'p': '𝐩', 'q': '𝐪', 'r': '𝐫', 's': '𝐬', 't': '𝐭',
            'u': '𝐮', 'v': '𝐯', 'w': '𝐰', 'x': '𝐱', 'y': '𝐲', 'z': '𝐳',
            'A': '𝐀', 'B': '𝐁', 'C': '𝐂', 'D': '𝐃', 'E': '𝐄', 'F': '𝐅', 'G': '𝐆', 'H': '𝐇', 'I': '𝐈', 'J': '𝐉',
            'K': '𝐊', 'L': '𝐋', 'M': '𝐌', 'N': '𝐍', 'O': '𝐎', 'P': '𝐏', 'Q': '𝐐', 'R': '𝐑', 'S': '𝐒', 'T': '𝐓',
            'U': '𝐔', 'V': '𝐕', 'W': '𝐖', 'X': '𝐗', 'Y': '𝐘', 'Z': '𝐙',
            '0': '𝟎', '1': '𝟏', '2': '𝟐', '3': '𝟑', '4': '𝟒', '5': '𝟓', '6': '𝟔', '7': '𝟕', '8': '𝟈', '9': '𝟗',
            ' ': ' ', '!': '!', '?': '?', '.': '.', ',': ',', '-': '−', '_': '_', '(': '(', ')': ')', '[': '[', ']': ']',
        }
        fancy_text = ''.join(bold_map.get(char, char) for char in text)
        return fancy_text

    def _get_next_insult(self, insult_type, user_id=None):
        if insult_type == 'ascii':
            if not self.ascii_insult_queue:
                self.ascii_insult_queue = list(BotConfig.ASCII_INSULTS)
                random.shuffle(self.ascii_insult_queue)
            insult = self.ascii_insult_queue.pop(0)
        elif insult_type == 'single':
            insult = random.choice(BotConfig.INSULT_MESSAGES)
        else:
            insult = random.choice(BotConfig.MASSIVE_LINED_INSULTS)
        if user_id:
            insult = f"# <@{user_id}> {insult.lstrip('# ')}"
        return insult

    async def _change_group_name(self, channel):
        if not isinstance(channel, discord.GroupChannel):
            return
        try:
            for i in range(1, 1001):
                new_name = f"Xo Owns You {i}"
                await channel.edit(name=new_name)
                await self.ui.log(f"Changed group chat name to '{new_name}'", "INFO")
                await asyncio.sleep(0.5 if i < 10 else 2)
        except discord.HTTPException as e:
            await self.ui.log(f"Failed to change group name: {str(e)}", "ERROR")
        except discord.Forbidden:
            await self.ui.log("No permission to change group chat name", "ERROR")

    async def _start_dual_spam(self, main_channel, alt_channel, user_id=None):
        self.spamming = True
        if self.alt_client:
            self.alt_client.spamming = True
        if isinstance(main_channel, discord.GroupChannel):
            asyncio.create_task(self._change_group_name(main_channel))
        if isinstance(alt_channel, discord.GroupChannel):
            asyncio.create_task(self._change_group_name(alt_channel))

        async def main_spam():
            while self.spamming:
                try:
                    insult_type = random.choice(['single', 'ascii', 'massive'])
                    insult = self._get_next_insult(insult_type, user_id)
                    await main_channel.send(insult)
                    await self.ui.log(f"Main bot sent: {insult[:50]}... ({insult_type})", "INFO")
                    await asyncio.sleep(self.spam_interval)
                except discord.HTTPException as e:
                    if not await self._handle_rate_limit(e, "Main spam", main_channel.id):
                        self.spamming = False
                        break
                except discord.Forbidden:
                    self.spamming = False
                    break

        async def alt_spam():
            while self.alt_client and self.alt_client.spamming:
                try:
                    insult_type = random.choice(['single', 'ascii', 'massive'])
                    insult = self._get_next_insult(insult_type, user_id)
                    await alt_channel.send(insult)
                    await self.ui.log(f"Alt account sent: {insult[:50]}... ({insult_type})", "INFO")
                    await asyncio.sleep(self.spam_interval)
                except discord.HTTPException as e:
                    if not await self._handle_rate_limit(e, "Alt spam", alt_channel.id):
                        self.alt_client.spamming = False
                        break
                except discord.Forbidden:
                    self.alt_client.spamming = False
                    break

        await asyncio.gather(main_spam(), alt_spam())

    def _register_events(self):
        @self.bot.event
        async def on_ready():
            self.is_command_response = True
            await self.ui.log(f"Bot logged in as {self.bot.user}", "INFO")
            await self.ui.log("Bot is ready and listening for messages", "INFO")
            self.is_command_response = False

        @self.bot.event
        async def on_message(message):
            if message.content.startswith(BotConfig.PREFIX):
                self.is_command_response = True
                await self.bot.process_commands(message)
                self.is_command_response = False
                return

            if (self.afk_status and
                (message.mentions and self.bot.user in message.mentions or
                 message.reference and message.reference.resolved.author == self.bot.user) and
                message.author != self.bot.user):
                channel_id = message.channel.id
                current_time = time.time()
                if (channel_id not in self.afk_cooldowns or
                    current_time - self.afk_cooldowns[channel_id] >= 30):
                    self.afk_cooldowns[channel_id] = current_time
                    afk_duration = int(time.time() - self.afk_start_time) // 60
                    afk_message = f"I'm currently AFK. Been away for {afk_duration} minute{'s' if afk_duration != 1 else ''}."
                    try:
                        self.is_command_response = True
                        await message.channel.send(f"```css\n{afk_message}\n```")
                        await self.ui.log(f"Sent AFK response to {message.author.id} in channel {channel_id}", "INFO")
                        self.is_command_response = False
                    except discord.HTTPException as e:
                        await self._handle_rate_limit(e, "Sending AFK response", channel_id)

            if message.author == self.bot.user:
                await self.ui.log(f"Sent message: '{message.content}' in channel {message.channel.id}", "INFO")
                
                if message.content.startswith(BotConfig.PREFIX):
                    await self.ui.log(f"Skipping conversions for command message {message.id}: '{message.content}'", "INFO")
                    return
                
                if self.random_reactions and not self.is_command_response:
                    emojis = self.autoreact_emojis.get(self.bot.user.id, BotConfig.REACTION_EMOJIS)
                    for emoji in emojis:
                        for attempt in range(3):
                            try:
                                await message.add_reaction(emoji)
                                await self.ui.log(f"Added reaction {emoji} to message {message.id}", "INFO")
                                await asyncio.sleep(0.5)
                                break
                            except discord.HTTPException as e:
                                if not await self._handle_rate_limit(e, "Adding self-reaction", message.channel.id):
                                    break

                if self.is_command_response:
                    await self.ui.log(f"Skipping conversions for command response message {message.id}", "INFO")
                    return

                if (self.wanted_enabled and 
                    (not self.wanted_channels or message.channel.id in self.wanted_channels)):
                    if not message.content.strip():
                        await self.ui.log(f"Skipping empty message for wanted message in channel {message.channel.id}", "INFO")
                        return
                    wanted_text = f"{message.content}\n{BotConfig.WANTED_MESSAGE}"
                    for attempt in range(3):
                        try:
                            await message.edit(content=wanted_text)
                            await self.ui.log(f"Edited message {message.id} to include wanted message", "INFO")
                            await asyncio.sleep(0.5)
                            break
                        except discord.HTTPException as e:
                            if not await self._handle_rate_limit(e, "Editing to wanted message", message.channel.id):
                                break

                elif (self.red_box_enabled and 
                      (not self.red_box_channels or message.channel.id in self.red_box_channels)):
                    if not message.content.strip():
                        await self.ui.log(f"Skipping empty message for red box in channel {message.channel.id}", "INFO")
                        return
                    red_box_text = f"```diff\n- {message.content}\n```"
                    for attempt in range(3):
                        try:
                            await message.edit(content=red_box_text)
                            await self.ui.log(f"Edited message {message.id} to red box format", "INFO")
                            await asyncio.sleep(0.5)
                            break
                        except discord.HTTPException as e:
                            if not await self._handle_rate_limit(e, "Editing to red box", message.channel.id):
                                break

                elif (self.bold_enabled and 
                      (not self.bold_channels or message.channel.id in self.bold_channels)):
                    if not message.content.strip():
                        await self.ui.log(f"Skipping empty message for bold conversion in channel {message.channel.id}", "INFO")
                        return
                    bold_text = f"# {message.content}"
                    if bold_text != message.content:
                        for attempt in range(3):
                            try:
                                await message.edit(content=bold_text)
                                await self.ui.log(f"Edited message {message.id} to bold format", "INFO")
                                await asyncio.sleep(0.5)
                                break
                            except discord.HTTPException as e:
                                if not await self._handle_rate_limit(e, "Editing to bold", message.channel.id):
                                    break

                elif (self.font_conversion_enabled and 
                      (not self.font_conversion_channels or message.channel.id in self.font_conversion_channels)):
                    if not message.content.strip():
                        await self.ui.log(f"Skipping empty message for font conversion in channel {message.channel.id}", "INFO")
                        return
                    fancy_text = self._convert_to_fancy_font(message.content)
                    if fancy_text != message.content:
                        for attempt in range(3):
                            try:
                                await message.edit(content=fancy_text)
                                await self.ui.log(f"Edited message {message.id} to fancy font", "INFO")
                                await asyncio.sleep(0.5)
                                break
                            except discord.HTTPException as e:
                                if not await self._handle_rate_limit(e, "Editing message", message.channel.id):
                                    break

            elif self.auto_reply_enabled and message.author.id == BotConfig.TARGET_USER_ID:
                await self.ui.log(f"Processing message from target {message.author.id}: '{message.content}'", "INFO")
                if time.time() - self.last_auto_reply_time >= self.auto_reply_cooldown:
                    self.last_auto_reply_time = time.time()
                    reply = random.choice(BotConfig.AUTO_REPLY_MESSAGES).format(BotConfig.TARGET_USER_ID)
                    try:
                        self.is_command_response = True
                        await (message.reply(f"```css\n{reply}\n```", mention_author=True) if self.auto_reply_reference else message.channel.send(f"```css\n{reply}\n```"))
                        await self.ui.log(f"Sent auto-reply: '{reply}' to message {message.id}", "INFO")
                        self.is_command_response = False
                    except discord.HTTPException as e:
                        await self._handle_rate_limit(e, "Sending auto-reply", message.channel.id)

            elif self.autoreact_enabled and message.author.id in self.autoreact_targets:
                permissions = message.channel.permissions_for(message.guild.me) if isinstance(message.channel, discord.TextChannel) else message.channel.permissions_for(message.author)
                if not permissions.add_reactions:
                    await self.ui.log(f"No permission to add reactions in channel {message.channel.id}", "WARNING")
                    return
                emojis = self.autoreact_emojis.get(message.author.id, [BotConfig.REACTION_EMOJIS[0]])
                for emoji in emojis:
                    for attempt in range(3):
                        try:
                            await message.add_reaction(emoji)
                            await self.ui.log(f"Added auto-reaction {emoji} to message {message.id} from {message.author.id}", "INFO")
                            await asyncio.sleep(0.5)
                            break
                        except discord.HTTPException as e:
                            if not await self._handle_rate_limit(e, "Adding auto-reaction", message.channel.id):
                                break

    def _register_commands(self):
        @self.bot.command()
        async def ping(ctx):
            self.is_command_response = True
            try:
                await ctx.send("```css\nPong!\n```")
                await self.ui.log("Ping executed", "INFO")
            finally:
                self.is_command_response = False
                
        @self.bot.command()
        async def help(ctx):
            self.is_command_response = True
            try:
                message = await ctx.send(BotConfig.MENU_PAGES[0])
                self.menu_messages[message.id] = 0
                await self.ui.log(f"Help menu sent, message ID {message.id}", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def next(ctx):
            self.is_command_response = True
            try:
                message_id = None
                async for message in ctx.channel.history(limit=100):
                    if message.author == self.bot.user and message.id in self.menu_messages:
                        message_id = message.id
                        break
                if message_id and message_id in self.menu_messages:
                    current_page = self.menu_messages[message_id]
                    if current_page < len(BotConfig.MENU_PAGES) - 1:
                        new_page = current_page + 1
                        self.menu_messages[message_id] = new_page
                        await message.edit(content=BotConfig.MENU_PAGES[new_page])
                        await self.ui.log(f"Switched to menu page {new_page + 1} for message {message_id}", "INFO")
                    else:
                        await ctx.send("```css\nThis is the last page!\n```")
                else:
                    await ctx.send("```css\nNo help menu found in recent messages!\n```")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def back(ctx):
            self.is_command_response = True
            try:
                message_id = None
                async for message in ctx.channel.history(limit=100):
                    if message.author == self.bot.user and message.id in self.menu_messages:
                        message_id = message.id
                        break
                if message_id and message_id in self.menu_messages:
                    current_page = self.menu_messages[message_id]
                    if current_page > 0:
                        new_page = current_page - 1
                        self.menu_messages[message_id] = new_page
                        await message.edit(content=BotConfig.MENU_PAGES[new_page])
                        await self.ui.log(f"Switched to menu page {new_page + 1} for message {message_id}", "INFO")
                    else:
                        await ctx.send("```css\nThis is the first page!\n```")
                else:
                    await ctx.send("```css\nNo help menu found in recent messages!\n```")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def spam(ctx, user_id: int = None):
            self.is_command_response = True
            try:
                if self.spamming:
                    await ctx.send("```css\nAlready spamming!\n```")
                    return
                self.ascii_insult_queue = []
                if self.alt_client and self.alt_client.is_ready():
                    alt_channel = self.alt_client.get_channel(ctx.channel.id)
                    if alt_channel:
                        await ctx.send("```css\nStarting dual spam with main and alt accounts!\n```")
                        await self._start_dual_spam(ctx.channel, alt_channel, user_id)
                    else:
                        await ctx.send("```css\nAlt account is not in this channel. Please add it to the group chat first.\n```")
                        await self.ui.log("Alt account not in channel", "WARNING")
                else:
                    self.spamming = True
                    await ctx.send("```css\nInsult barrage unleashed!\n```")
                    if isinstance(ctx.channel, discord.GroupChannel):
                        asyncio.create_task(self._change_group_name(ctx.channel))
                    while self.spamming:
                        try:
                            insult_type = random.choice(['single', 'ascii', 'massive'])
                            insult = self._get_next_insult(insult_type, user_id)
                            await ctx.send(insult)
                            await self.ui.log(f"Main bot sent: {insult[:50]}... ({insult_type})", "INFO")
                            await asyncio.sleep(self.spam_interval)
                        except discord.HTTPException as e:
                            if not await self._handle_rate_limit(e, "Spamming", ctx.channel.id):
                                self.spamming = False
                                break
                        except discord.Forbidden:
                            self.spamming = False
                            break
                await self.ui.log("Spam command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def spamall(ctx):
            self.is_command_response = True
            try:
                if self.spamall_active or self.spamming or self.raiding:
                    await ctx.send("```css\nAnother operation is already active!\n```")
                    return
                self.spamall_active = True
                self.ascii_insult_queue = []
                channels = [c for c in self.bot.get_all_channels() if isinstance(c, (discord.TextChannel, discord.DMChannel))]
                channels = channels[:BotConfig.MAX_CONCURRENT_TASKS]
                for channel in channels:
                    asyncio.create_task(self._spam_channel(channel))
                await ctx.send("```css\nSpamming all accessible channels...\n```")
                await self.ui.log("Spamall command initiated", "INFO")
            finally:
                self.is_command_response = False

        async def _spam_channel(self, channel):
            try:
                permissions = channel.permissions_for(channel.guild.me if isinstance(channel, discord.TextChannel) else channel.recipient)
                if not permissions.send_messages:
                    await self.ui.log(f"No permission to send messages in {channel}", "WARNING")
                    return
                while self.spamall_active:
                    insult_type = random.choice(['single', 'ascii', 'massive'])
                    insult = self._get_next_insult(insult_type)
                    await channel.send(insult)
                    await asyncio.sleep(self.spam_interval)
            except (discord.HTTPException, discord.Forbidden) as e:
                await self.ui.log(f"Failed to spam in {channel}: {str(e)}", "ERROR")

        @self.bot.command()
        async def raid(ctx, guild_id: int):
            self.is_command_response = True
            try:
                if self.spamall_active or self.spamming or self.raiding:
                    await ctx.send("```css\nAnother operation is already active!\n```")
                    return
                guild = self.bot.get_guild(guild_id)
                if not guild:
                    await ctx.send("```css\nGuild not found or bot is not a member of the guild!\n```")
                    await self.ui.log(f"Guild {guild_id} not found or inaccessible", "ERROR")
                    return
                self.raiding = True
                self.raid_guild_id = guild_id
                self.ascii_insult_queue = []
                channels = [c for c in guild.channels if isinstance(c, discord.TextChannel)]
                accessible_channels = []
                for channel in channels:
                    permissions = channel.permissions_for(guild.me)
                    if permissions.send_messages:
                        accessible_channels.append(channel)
                    else:
                        await self.ui.log(f"No permission to send messages in {channel.name} (Guild: {guild.name})", "WARNING")
                if not accessible_channels:
                    await ctx.send("```css\nNo accessible text channels found in the guild!\n```")
                    await self.ui.log(f"No accessible channels in guild {guild_id}", "ERROR")
                    self.raiding = False
                    return
                accessible_channels = accessible_channels[:BotConfig.MAX_CONCURRENT_TASKS]
                await ctx.send(f"```css\nInitiating raid on guild {guild.name} (ID: {guild_id})...\n```")
                await self.ui.log(f"Found {len(accessible_channels)} accessible channels in guild {guild_id}", "INFO")
                for channel in channels:
                    asyncio.create_task(self._raid_channel(channel))
                await self.ui.log(f"Raid command initiated on guild {guild_id}", "INFO")
            finally:
                self.is_command_response = False

        async def _raid_channel(self, channel):
            try:
                await self.ui.log(f"Starting raid in channel {channel.name} (Guild: {channel.guild.name})", "INFO")
                while self.raiding and self.raid_guild_id == channel.guild.id:
                    insult_type = random.choice(['single', 'ascii', 'massive'])
                    insult = self._get_next_insult(insult_type)
                    await channel.send(insult)
                    await asyncio.sleep(self.spam_interval)
            except discord.Forbidden as e:
                await self.ui.log(f"Permission error in {channel.name}: {str(e)}", "ERROR")
                self.raiding = False
            except discord.HTTPException as e:
                if not await self._handle_rate_limit(e, "Raiding", channel.id):
                    await self.ui.log(f"HTTP error in {channel.name}: {str(e)}", "ERROR")
                    self.raiding = False
            except Exception as e:
                await self.ui.log(f"Unexpected error in {channel.name}: {str(e)}", "ERROR")
                self.raiding = False

        @self.bot.command()
        async def spamfast(ctx):
            self.is_command_response = True
            try:
                self.spam_interval = 0.1
                await ctx.send("```css\nFast spam enabled (0.1s interval).\n```")
                await self.ui.log("Spam interval set to 0.1s", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def spamslow(ctx):
            self.is_command_response = True
            try:
                self.spam_interval = 0.5
                await ctx.send("```css\nSlow spam enabled (0.5s interval).\n```")
                await self.ui.log("Spam interval set to 0.5s", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def stop(ctx):
            self.is_command_response = True
            try:
                self.spamming = self.spamall_active = self.raiding = False
                if self.alt_client:
                    self.alt_client.spamming = False
                self.raid_guild_id = None
                self.ascii_insult_queue = []
                await ctx.send("```css\nAll operations stopped.\n```")
                await self.ui.log("All operations stopped", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def setemoji(ctx, emoji):
            self.is_command_response = True
            try:
                await ctx.message.add_reaction(emoji)
                BotConfig.REACTION_EMOJIS = [emoji]
                await ctx.send(f"```css\nReaction emoji set to {emoji}\n```")
                await self.ui.log("Setemoji command executed", "INFO")
            except discord.HTTPException:
                await ctx.send("```css\nInvalid emoji.\n```")
                await self.ui.log("Setemoji failed: Invalid emoji", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def togglereact(ctx):
            self.is_command_response = True
            try:
                self.random_reactions = not self.random_reactions
                await ctx.send(f"```css\nSelf-reactions {'enabled' if self.random_reactions else 'disabled'}.\n```")
                await self.ui.log("Togglereact command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def pingall(ctx):
            self.is_command_response = True
            try:
                if isinstance(ctx.channel, discord.DMChannel):
                    await ctx.send("```css\nCannot ping in DMs!\n```")
                    return
                members = random.sample([m for m in ctx.channel.members if not m.bot and m != ctx.author], min(5, len(ctx.channel.members)))
                await ctx.send("```css\n{' '.join(m.mention for m in members)} Roasted!\n```")
                await self.ui.log("Pingall command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def setstatus(ctx, *, status_name: str):
            self.is_command_response = True
            try:
                await self.bot.change_presence(activity=discord.Game(name=status_name))
                await ctx.send(f"```css\nStatus set to: {status_name}\n```")
                await self.ui.log("Setstatus command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def insultgen(ctx):
            self.is_command_response = True
            try:
                bases = ["Your {0} is so weak, {1}.", "You're the kind of {0} who'd {1}.", "Your {0} is a {1}."]
                insult = random.choice(bases).format(random.choice(['firewall', 'password', 'network']), random.choice(['an open door', 'hackers laugh', 'a neon sign']))
                await ctx.send(f"```css\n# {insult}\n```")
                await self.ui.log("Insultgen command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def clear(ctx, count: int):
            self.is_command_response = True
            try:
                if not 1 <= count <= 100:
                    await ctx.send("```css\nCount must be between 1 and 100.\n```")
                    return
                deleted = 0
                async for message in ctx.channel.history(limit=100):
                    if message.author == self.bot.user and deleted < count:
                        await message.delete()
                        deleted += 1
                await ctx.send(f"```css\nDeleted {deleted} messages.\n```")
                await self.ui.log("Clear command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def togglereply(ctx):
            self.is_command_response = True
            try:
                self.auto_reply_enabled = not self.auto_reply_enabled
                await ctx.send(f"```css\nAuto-replies {'enabled' if self.auto_reply_enabled else 'disabled'}.\n```")
                await self.ui.log("Togglereply command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def setreplytarget(ctx, user_id: int):
            self.is_command_response = True
            try:
                BotConfig.TARGET_USER_ID = user_id
                await ctx.send(f"```css\nAuto-reply target set to <@{user_id}>.\n```")
                await self.ui.log("Setreplytarget command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def setautoreact(ctx, user_id: int, *emojis):
            self.is_command_response = True
            try:
                if not emojis:
                    emojis = [BotConfig.REACTION_EMOJIS[0]]
                valid_emojis = []
                for emoji in emojis:
                    try:
                        await ctx.message.add_reaction(emoji)
                        valid_emojis.append(emoji)
                    except discord.HTTPException:
                        await self.ui.log(f"Invalid emoji {emoji} in setautoreact", "WARNING")
                if not valid_emojis:
                    await ctx.send("```css\nNo valid emojis provided.\n```")
                    await self.ui.log("Setautoreact failed: No valid emojis", "ERROR")
                    return
                self.autoreact_enabled = True
                self.autoreact_targets.add(user_id)
                self.autoreact_emojis[user_id] = valid_emojis
                emoji_list = ', '.join(valid_emojis)
                await ctx.send(f"```css\nAdded auto-react for <@{user_id}> with {emoji_list}. Current targets: {', '.join(f'<@{uid}> ({", ".join(self.autoreact_emojis[uid])})' for uid in self.autoreact_targets)}\n```")
                await self.ui.log(f"Setautoreact command executed for user {user_id} with emojis {emoji_list}", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def removeautoreact(ctx, user_id: int):
            self.is_command_response = True
            try:
                if user_id in self.autoreact_targets:
                    self.autoreact_targets.remove(user_id)
                    if user_id in self.autoreact_emojis:
                        del self.autoreact_emojis[user_id]
                    await ctx.send(f"```css\nRemoved auto-react for <@{user_id}>. Current targets: {', '.join(f'<@{uid}> ({", ".join(self.autoreact_emojis[uid])})' for uid in self.autoreact_targets) or 'None'}\n```")
                else:
                    await ctx.send(f"```css\nUser <@{user_id}> is not in the auto-react list.\n```")
                await self.ui.log(f"Removeautoreact command executed for user {user_id}", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def toggleautoreact(ctx):
            self.is_command_response = True
            try:
                self.autoreact_enabled = not self.autoreact_enabled
                await ctx.send(f"```css\nAuto-reactions {'enabled' if self.autoreact_enabled else 'disabled'}.\n```")
                await self.ui.log("Toggleautoreact command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def togglereplyref(ctx):
            self.is_command_response = True
            try:
                self.auto_reply_reference = not self.auto_reply_reference
                await ctx.send(f"```css\nReply referencing {'enabled' if self.auto_reply_reference else 'disabled'}.\n```")
                await self.ui.log("Togglereplyref command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def togglefont(ctx):
            self.is_command_response = True
            try:
                self.font_conversion_enabled = not self.font_conversion_enabled
                await ctx.send(f"```css\nAutomatic font conversion {'enabled' if self.font_conversion_enabled else 'disabled'}.\n```")
                await self.ui.log("Togglefont command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def fontchannel(ctx, action: str, channel_id: int = None):
            self.is_command_response = True
            try:
                if action.lower() not in ['add', 'remove']:
                    await ctx.send("```css\nInvalid action. Use 'add' or 'remove'.\n```")
                    return
                if action.lower() == 'add':
                    if channel_id:
                        self.font_conversion_channels.add(channel_id)
                        await ctx.send(f"```css\nFont conversion enabled for channel <#{channel_id}>.\n```")
                        await self.ui.log(f"Added channel {channel_id} for font conversion", "INFO")
                    else:
                        self.font_conversion_channels.add(ctx.channel.id)
                        await ctx.send("```css\nFont conversion enabled for this channel.\n```")
                        await self.ui.log(f"Added channel {ctx.channel.id} for font conversion", "INFO")
                elif action.lower() == 'remove':
                    if channel_id:
                        self.font_conversion_channels.discard(channel_id)
                        await ctx.send(f"```css\nFont conversion disabled for channel <#{channel_id}>.\n```")
                        await self.ui.log(f"Removed channel {channel_id} from font conversion", "INFO")
                    else:
                        self.font_conversion_channels.discard(ctx.channel.id)
                        await ctx.send("```css\nFont conversion disabled for this channel.\n```")
                        await self.ui.log(f"Removed channel {ctx.channel.id} from font conversion", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def toggleredbox(ctx):
            self.is_command_response = True
            try:
                self.red_box_enabled = not self.red_box_enabled
                await ctx.send(f"```css\nRed box message conversion {'enabled' if self.red_box_enabled else 'disabled'}.\n```")
                await self.ui.log("Toggleredbox command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def redboxchannel(ctx, action: str, channel_id: int = None):
            self.is_command_response = True
            try:
                if action.lower() not in ['add', 'remove']:
                    await ctx.send("```css\nInvalid action. Use 'add' or 'remove'.\n```")
                    return
                if action.lower() == 'add':
                    if channel_id:
                        self.red_box_channels.add(channel_id)
                        await ctx.send(f"```css\nRed box conversion enabled for channel <#{channel_id}>.\n```")
                        await self.ui.log(f"Added channel {channel_id} for red box conversion", "INFO")
                    else:
                        self.red_box_channels.add(ctx.channel.id)
                        await ctx.send("```css\nRed box conversion enabled for this channel.\n```")
                        await self.ui.log(f"Added channel {ctx.channel.id} for red box conversion", "INFO")
                elif action.lower() == 'remove':
                    if channel_id:
                        self.red_box_channels.discard(channel_id)
                        await ctx.send(f"```css\nRed box conversion disabled for channel <#{channel_id}>.\n```")
                        await self.ui.log(f"Removed channel {channel_id} from red box conversion", "INFO")
                    else:
                        self.red_box_channels.discard(ctx.channel.id)
                        await ctx.send("```css\nRed box conversion disabled for this channel.\n```")
                        await self.ui.log(f"Removed channel {ctx.channel.id} from red box conversion", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def togglebold(ctx):
            self.is_command_response = True
            try:
                self.bold_enabled = not self.bold_enabled
                await ctx.send(f"```css\nBold message conversion {'enabled' if self.bold_enabled else 'disabled'}.\n```")
                await self.ui.log("Togglebold command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def boldchannel(ctx, action: str, channel_id: int = None):
            self.is_command_response = True
            try:
                if action.lower() not in ['add', 'remove']:
                    await ctx.send("```css\nInvalid action. Use 'add' or 'remove'.\n```")
                    return
                if action.lower() == 'add':
                    if channel_id:
                        self.bold_channels.add(channel_id)
                        await ctx.send(f"```css\nBold conversion enabled for channel <#{channel_id}>.\n```")
                        await self.ui.log(f"Added channel {channel_id} for bold conversion", "INFO")
                    else:
                        self.bold_channels.add(ctx.channel.id)
                        await ctx.send("```css\nBold conversion enabled for this channel.\n```")
                        await self.ui.log(f"Added channel {ctx.channel.id} for bold conversion", "INFO")
                elif action.lower() == 'remove':
                    if channel_id:
                        self.bold_channels.discard(channel_id)
                        await ctx.send(f"```css\nBold conversion disabled for channel <#{channel_id}>.\n```")
                        await self.ui.log(f"Removed channel {channel_id} from bold conversion", "INFO")
                    else:
                        self.bold_channels.discard(ctx.channel.id)
                        await ctx.send("```css\nBold conversion disabled for this channel.\n```")
                        await self.ui.log(f"Removed channel {ctx.channel.id} from bold conversion", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def togglewanted(ctx):
            self.is_command_response = True
            try:
                self.wanted_enabled = not self.wanted_enabled
                await ctx.send(f"```css\nFBI surveillance message conversion {'enabled' if self.wanted_enabled else 'disabled'}.\n```")
                await self.ui.log("Togglewanted command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def wantedchannel(ctx, action: str, channel_id: int = None):
            self.is_command_response = True
            try:
                if action.lower() not in ['add', 'remove']:
                    await ctx.send("```css\nInvalid action. Use 'add' or 'remove'.\n```")
                    return
                if action.lower() == 'add':
                    if channel_id:
                        self.wanted_channels.add(channel_id)
                        await ctx.send(f"```css\nFBI surveillance message conversion enabled for channel <#{channel_id}>.\n```")
                        await self.ui.log(f"Added channel {channel_id} for wanted message conversion", "INFO")
                    else:
                        self.wanted_channels.add(ctx.channel.id)
                        await ctx.send(f"```css\nFBI surveillance message conversion enabled for this channel.\n```")
                        await self.ui.log(f"Added channel {ctx.channel.id} for wanted message conversion", "INFO")
                elif action.lower() == 'remove':
                    if channel_id:
                        self.wanted_channels.discard(channel_id)
                        await ctx.send(f"```css\nFBI surveillance message conversion disabled for channel <#{channel_id}>.\n```")
                        await self.ui.log(f"Removed channel {channel_id} from wanted message conversion", "INFO")
                    else:
                        self.wanted_channels.discard(ctx.channel.id)
                        await ctx.send(f"```css\nFBI surveillance message conversion disabled for this channel.\n```")
                        await self.ui.log(f"Removed channel {ctx.channel.id} from wanted message conversion", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def afkcheck(ctx, user_id: int):
            self.is_command_response = True
            try:
                await ctx.send(f"```css\nChecking AFK status for <@{user_id}>... Countdown started!\n```")
                for i in range(5, 0, -1):
                    await ctx.send(f"```css\n{i}...\n```")
                    await asyncio.sleep(1)
                insult = self._get_next_insult('single', user_id)
                await ctx.send(f"```css\n{insult}\n```")
                await self.ui.log(f"AFK check completed for user {user_id}", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def afk(ctx):
            self.is_command_response = True
            try:
                self.afk_status = not self.afk_status
                if self.afk_status:
                    self.afk_start_time = time.time()
                    self.afk_cooldowns = {}
                    await ctx.send("```css\nAFK mode enabled.\n```")
                else:
                    await ctx.send("```css\nAFK mode disabled.\n```")
                await self.ui.log("Afk command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def lookupuser(ctx, username: str):
            self.is_command_response = True
            try:
                await self.osint.check_username(username, ctx)
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def lookupemail(ctx, email: str):
            self.is_command_response = True
            try:
                await self.osint.check_email(email, ctx)
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def lookupphone(ctx, phone: str):
            self.is_command_response = True
            try:
                await self.osint.check_phone(phone, ctx)
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def lookupimei(ctx, imei: str):
            self.is_command_response = True
            try:
                await self.osint.check_imei(imei, ctx)
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def dataleak(ctx, query_type: str, *, query: str):
            self.is_command_response = True
            try:
                await self.osint.check_dataleak(query_type, query, ctx)
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def nick(ctx, *, nickname: str):
            self.is_command_response = True
            try:
                await ctx.guild.me.edit(nick=nickname)
                await ctx.send(f"```css\nNickname changed to {nickname}\n```")
                await self.ui.log("Nick command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to change nickname!\n```")
                await self.ui.log("Nick command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def massnick(ctx, *, nickname: str):
            self.is_command_response = True
            try:
                for member in ctx.guild.members:
                    try:
                        await member.edit(nick=nickname)
                        await asyncio.sleep(0.1)
                    except discord.Forbidden:
                        await self.ui.log(f"No permission to change nickname for {member.id}", "WARNING")
                    except discord.HTTPException as e:
                        await self.ui.log(f"Failed to change nickname for {member.id}: {str(e)}", "ERROR")
                await ctx.send(f"```css\nMass nickname change to {nickname} initiated.\n```")
                await self.ui.log("Massnick command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def ban(ctx, user_id: int):
            self.is_command_response = True
            try:
                user = await self.bot.fetch_user(user_id)
                await ctx.guild.ban(user)
                await ctx.send(f"```css\nBanned user {user_id}\n```")
                await self.ui.log("Ban command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to ban!\n```")
                await self.ui.log("Ban command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def kick(ctx, user_id: int):
            self.is_command_response = True
            try:
                user = await self.bot.fetch_user(user_id)
                await ctx.guild.kick(user)
                await ctx.send(f"```css\nKicked user {user_id}\n```")
                await self.ui.log("Kick command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to kick!\n```")
                await self.ui.log("Kick command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def mute(ctx, user_id: int):
            self.is_command_response = True
            try:
                member = ctx.guild.get_member(user_id)
                await member.edit(mute=True)
                await ctx.send(f"```css\nMuted user {user_id}\n```")
                await self.ui.log("Mute command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to mute!\n```")
                await self.ui.log("Mute command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def unmute(ctx, user_id: int):
            self.is_command_response = True
            try:
                member = ctx.guild.get_member(user_id)
                await member.edit(mute=False)
                await ctx.send(f"```css\nUnmuted user {user_id}\n```")
                await self.ui.log("Unmute command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to unmute!\n```")
                await self.ui.log("Unmute command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def slowmode(ctx, seconds: int):
            self.is_command_response = True
            try:
                await ctx.channel.edit(slowmode_delay=seconds)
                await ctx.send(f"```css\nSlowmode set to {seconds} seconds.\n```")
                await self.ui.log("Slowmode command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to set slowmode!\n```")
                await self.ui.log("Slowmode command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def lockchannel(ctx):
            self.is_command_response = True
            try:
                overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
                overwrite.send_messages = False
                await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
                await ctx.send("```css\nChannel locked.\n```")
                await self.ui.log("Lockchannel command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to lock channel!\n```")
                await self.ui.log("Lockchannel command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def unlockchannel(ctx):
            self.is_command_response = True
            try:
                overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
                overwrite.send_messages = None
                await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
                await ctx.send("```css\nChannel unlocked.\n```")
                await self.ui.log("Unlockchannel command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to unlock channel!\n```")
                await self.ui.log("Unlockchannel command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def channelcreate(ctx, *, name: str):
            self.is_command_response = True
            try:
                await ctx.guild.create_text_channel(name)
                await ctx.send(f"```css\nCreated channel '{name}'.\n```")
                await self.ui.log("Channelcreate command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to create channel!\n```")
                await self.ui.log("Channelcreate command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def channeldelete(ctx, channel_id: int):
            self.is_command_response = True
            try:
                channel = self.bot.get_channel(channel_id)
                await channel.delete()
                await ctx.send(f"```css\nDeleted channel {channel_id}.\n```")
                await self.ui.log("Channeldelete command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to delete channel!\n```")
                await self.ui.log("Channeldelete command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def rolecreate(ctx, *, name: str):
            self.is_command_response = True
            try:
                await ctx.guild.create_role(name=name)
                await ctx.send(f"```css\nCreated role '{name}'.\n```")
                await self.ui.log("Rolecreate command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to create role!\n```")
                await self.ui.log("Rolecreate command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def roledelete(ctx, role_id: int):
            self.is_command_response = True
            try:
                role = ctx.guild.get_role(role_id)
                await role.delete()
                await ctx.send(f"```css\nDeleted role {role_id}.\n```")
                await self.ui.log("Roledelete command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to delete role!\n```")
                await self.ui.log("Roledelete command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def massrole(ctx, role_id: int):
            self.is_command_response = True
            try:
                role = ctx.guild.get_role(role_id)
                for member in ctx.guild.members:
                    try:
                        await member.add_roles(role)
                        await asyncio.sleep(0.1)
                    except discord.Forbidden:
                        await self.ui.log(f"No permission to add role {role_id} to {member.id}", "WARNING")
                    except discord.HTTPException as e:
                        await self.ui.log(f"Failed to add role {role_id} to {member.id}: {str(e)}", "ERROR")
                await ctx.send(f"```css\nMass role assignment to {role.name} initiated.\n```")
                await self.ui.log("Massrole command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def purge(ctx, count: int):
            self.is_command_response = True
            try:
                if not 1 <= count <= 100:
                    await ctx.send("```css\nCount must be between 1 and 100.\n```")
                    return
                deleted = await ctx.channel.purge(limit=count)
                await ctx.send(f"```css\nPurged {len(deleted)} messages.\n```")
                await self.ui.log("Purge command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to purge messages!\n```")
                await self.ui.log("Purge command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def embed(ctx, title: str, *, description: str):
            self.is_command_response = True
            try:
                embed = discord.Embed(title=title, description=description, color=0xff0000)
                await ctx.send(embed=embed)
                await self.ui.log("Embed command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def dm(ctx, user_id: int, *, message: str):
            self.is_command_response = True
            try:
                user = await self.bot.fetch_user(user_id)
                await user.send(f"```css\n{message}\n```")
                await ctx.send(f"```css\nSent DM to {user_id}.\n```")
                await self.ui.log("DM command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nCannot DM user {user_id} - Blocked or privacy settings.\n```")
                await self.ui.log("DM command failed: Forbidden", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def massdm(ctx, *, message: str):
            self.is_command_response = True
            try:
                for member in ctx.guild.members:
                    try:
                        await member.send(f"```css\n{message}\n```")
                        await asyncio.sleep(0.1)
                    except discord.Forbidden:
                        await self.ui.log(f"Cannot DM {member.id} - Blocked or privacy settings", "WARNING")
                    except discord.HTTPException as e:
                        await self.ui.log(f"Failed to DM {member.id}: {str(e)}", "ERROR")
                await ctx.send("```css\nMass DM initiated.\n```")
                await self.ui.log("Massdm command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def serverinfo(ctx):
            self.is_command_response = True
            try:
                guild = ctx.guild
                embed = discord.Embed(title=f"{guild.name} Info", color=0xff0000)
                embed.add_field(name="ID", value=guild.id, inline=True)
                embed.add_field(name="Owner", value=guild.owner, inline=True)
                embed.add_field(name="Member Count", value=guild.member_count, inline=True)
                embed.add_field(name="Created At", value=guild.created_at.strftime("%Y-%m-%d"), inline=True)
                await ctx.send(embed=embed)
                await self.ui.log("Serverinfo command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def userinfo(ctx, user_id: int):
            self.is_command_response = True
            try:
                user = await self.bot.fetch_user(user_id)
                embed = discord.Embed(title=f"{user.name} Info", color=0xff0000)
                embed.add_field(name="ID", value=user.id, inline=True)
                embed.add_field(name="Created At", value=user.created_at.strftime("%Y-%m-%d"), inline=True)
                await ctx.send(embed=embed)
                await self.ui.log("Userinfo command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def avatar(ctx, user_id: int):
            self.is_command_response = True
            try:
                user = await self.bot.fetch_user(user_id)
                await ctx.send(user.avatar.url if user.avatar else "```css\nNo avatar found.\n```")
                await self.ui.log("Avatar command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def banner(ctx, user_id: int):
            self.is_command_response = True
            try:
                user = await self.bot.fetch_user(user_id)
                await ctx.send(user.banner.url if user.banner else "```css\nNo banner found.\n```")
                await self.ui.log("Banner command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def activity(ctx, user_id: int):
            self.is_command_response = True
            try:
                member = ctx.guild.get_member(user_id)
                activity = member.activity.name if member.activity else "None"
                await ctx.send(f"```css\nActivity: {activity}\n```")
                await self.ui.log("Activity command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def roles(ctx):
            self.is_command_response = True
            try:
                role_list = ", ".join(role.name for role in ctx.guild.roles)
                await ctx.send(f"```css\nRoles: {role_list}\n```")
                await self.ui.log("Roles command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def channels(ctx):
            self.is_command_response = True
            try:
                channel_list = ", ".join(channel.name for channel in ctx.guild.channels)
                await ctx.send(f"```css\nChannels: {channel_list}\n```")
                await self.ui.log("Channels command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def invites(ctx):
            self.is_command_response = True
            try:
                invites = await ctx.guild.invites()
                invite_list = ", ".join(invite.code for invite in invites)
                await ctx.send(f"```css\nInvites: {invite_list}\n```")
                await self.ui.log("Invites command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def bans(ctx):
            self.is_command_response = True
            try:
                banned_users = await ctx.guild.bans()
                ban_list = ", ".join(str(ban.user) for ban in banned_users)
                await ctx.send(f"```css\nBanned Users: {ban_list}\n```")
                await self.ui.log("Bans command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def nuke(ctx):
            self.is_command_response = True
            try:
                await ctx.channel.clone()
                await ctx.channel.delete()
                await self.ui.log("Nuke command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to nuke channel!\n```")
                await self.ui.log("Nuke command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def webhook(ctx, url: str):
            self.is_command_response = True
            try:
                async with aiohttp.ClientSession() as session:
                    webhook = discord.Webhook.from_url(url, session=session)
                    await webhook.send("```css\nWebhook test message!\n```")
                await ctx.send("```css\nWebhook message sent.\n```")
                await self.ui.log("Webhook command executed", "INFO")
            except discord.InvalidArgument:
                await ctx.send("```css\nInvalid webhook URL!\n```")
                await self.ui.log("Webhook command failed: Invalid URL", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def pin(ctx, message_id: int):
            self.is_command_response = True
            try:
                message = await ctx.channel.fetch_message(message_id)
                await message.pin()
                await ctx.send(f"```css\nPinned message {message_id}.\n```")
                await self.ui.log("Pin command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to pin message!\n```")
                await self.ui.log("Pin command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def unpin(ctx, message_id: int):
            self.is_command_response = True
            try:
                message = await ctx.channel.fetch_message(message_id)
                await message.unpin()
                await ctx.send(f"```css\nUnpinned message {message_id}.\n```")
                await self.ui.log("Unpin command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to unpin message!\n```")
                await self.ui.log("Unpin command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def react(ctx, message_id: int, emoji: str):
            self.is_command_response = True
            try:
                message = await ctx.channel.fetch_message(message_id)
                await message.add_reaction(emoji)
                await ctx.send(f"```css\nReacted with {emoji} to message {message_id}.\n```")
                await self.ui.log("React command executed", "INFO")
            except discord.HTTPException:
                await ctx.send("```css\nInvalid emoji or no permission!\n```")
                await self.ui.log("React command failed: Invalid emoji or permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def unreact(ctx, message_id: int, emoji: str):
            self.is_command_response = True
            try:
                message = await ctx.channel.fetch_message(message_id)
                await message.remove_reaction(emoji, self.bot.user)
                await ctx.send(f"```css\nRemoved {emoji} reaction from message {message_id}.\n```")
                await self.ui.log("Unreact command executed", "INFO")
            except discord.HTTPException:
                await ctx.send("```css\nInvalid emoji or no permission!\n```")
                await self.ui.log("Unreact command failed: Invalid emoji or permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def thread(ctx, name: str):
            self.is_command_response = True
            try:
                thread = await ctx.channel.create_thread(name=name)
                await ctx.send(f"```css\nCreated thread '{name}' with ID {thread.id}.\n```")
                await self.ui.log("Thread command executed", "INFO")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to create thread!\n```")
                await self.ui.log("Thread command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def lockthread(ctx):
            self.is_command_response = True
            try:
                if isinstance(ctx.channel, discord.Thread):
                    await ctx.channel.edit(locked=True)
                    await ctx.send("```css\nThread locked.\n```")
                    await self.ui.log("Lockthread command executed", "INFO")
                else:
                    await ctx.send("```css\nNot in a thread!\n```")
                    await self.ui.log("Lockthread command failed: Not in thread", "ERROR")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to lock thread!\n```")
                await self.ui.log("Lockthread command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def unlockthread(ctx):
            self.is_command_response = True
            try:
                if isinstance(ctx.channel, discord.Thread):
                    await ctx.channel.edit(locked=False)
                    await ctx.send("```css\nThread unlocked.\n```")
                    await self.ui.log("Unlockthread command executed", "INFO")
                else:
                    await ctx.send("```css\nNot in a thread!\n```")
                    await self.ui.log("Unlockthread command failed: Not in thread", "ERROR")
            except discord.Forbidden:
                await ctx.send("```css\nNo permission to unlock thread!\n```")
                await self.ui.log("Unlockthread command failed: No permission", "ERROR")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def stats(ctx):
            self.is_command_response = True
            try:
                cpu_percent = psutil.cpu_percent()
                memory = psutil.virtual_memory()
                embed = discord.Embed(title="Bot Stats", color=0xff0000)
                embed.add_field(name="CPU Usage", value=f"{cpu_percent}%", inline=True)
                embed.add_field(name="Memory Usage", value=f"{memory.percent}%", inline=True)
                embed.add_field(name="Uptime", value=f"{int(time.time() - self.bot.uptime)} seconds", inline=True)
                await ctx.send(embed=embed)
                await self.ui.log("Stats command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def restart(ctx):
            self.is_command_response = True
            try:
                await ctx.send("```css\nRestarting bot...\n```")
                await self.bot.close()
                python = sys.executable
                os.execl(python, python, *sys.argv)
                await self.ui.log("Restart command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def shutdown(ctx):
            self.is_command_response = True
            try:
                await ctx.send("```css\nShutting down...\n```")
                await self.osint.close_all_sessions()
                if self.alt_client and not self.alt_client.is_closed():
                    await self.alt_client.close()
                await self.bot.close()
                await self.ui.log("Shutdown command executed", "INFO")
                sys.exit(0)
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def getfucked(ctx):
            self.is_command_response = True
            try:
                await ctx.send("```css\nUnleashing full insult barrage!\n```")
                for _ in range(5):
                    insult_type = random.choice(['single', 'ascii', 'massive'])
                    insult = self._get_next_insult(insult_type)
                    await ctx.send(insult)
                    await asyncio.sleep(0.2)
                await self.ui.log("Getfucked command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def debug(ctx, *, message: str):
            self.is_command_response = True
            try:
                if self.font_conversion_enabled:
                    debug_text = self._convert_to_fancy_font(message)
                    await ctx.send(f"```css\nFont Debug: {debug_text}\n```")
                if self.red_box_enabled:
                    debug_text = f"```diff\n- {message}\n```"
                    await ctx.send(f"```css\nRed Box Debug: {debug_text}\n```")
                if self.bold_enabled:
                    debug_text = f"# {message}"
                    await ctx.send(f"```css\nBold Debug: {debug_text}\n```")
                if self.wanted_enabled:
                    debug_text = f"{message}\n{BotConfig.WANTED_MESSAGE}"
                    await ctx.send(f"```css\nWanted Debug: {debug_text}\n```")
                await self.ui.log("Debug command executed", "INFO")
            finally:
                self.is_command_response = False

        @self.bot.command()
        async def inviteandspam(ctx):
            self.is_command_response = True
            try:
                if not self.alt_token:
                    await ctx.send("```css\nNo alt token set! Use 'sudo settoken <token>' first.\n```")
                    return
                if self.alt_client and self.alt_client.is_ready():
                    alt_channel = self.alt_client.get_channel(ctx.channel.id)
                    if alt_channel:
                        await ctx.send("```css\nStarting dual spam with invite...\n```")
                        await self._start_dual_spam(ctx.channel, alt_channel)
                    else:
                        await ctx.send("```css\nAlt account not in this channel. Please add it to the group chat first.\n```")
                        await self.ui.log("Alt account not in channel", "WARNING")
                else:
                    await ctx.send("```css\nAlt account not ready. Please wait or check token.\n```")
                    await self.ui.log("Inviteandspam failed: Alt account not ready", "ERROR")
            finally:
                self.is_command_response = False

    async def run(self):
        self.bot.uptime = time.time()
        await self.bot.start(self.token)

async def main():
    tokens = []
    print("Enter bot tokens (up to 50). Press Enter without text to finish:")
    while len(tokens) < BotConfig.MAX_BOTS:
        token = input(f"Token {len(tokens) + 1} (or press Enter to finish): ").strip()
        if not token:
            break
        tokens.append(token)
    
    if not tokens:
        print("No tokens provided. Exiting.")
        return

    bots = [XoBot(token, f"Bot_{i}") for i, token in enumerate(tokens)]
    tasks = [bot.run() for bot in bots]
    
    try:
        await asyncio.gather(*tasks)
    except KeyboardInterrupt:
        for bot in bots:
            await bot.osint.close_all_sessions()
            if bot.alt_client and not bot.alt_client.is_closed():
                await bot.alt_client.close()
            await bot.bot.close()
    except Exception as e:
        print(f"Error: {str(e)}")
        for bot in bots:
            await bot.osint.close_all_sessions()
            if bot.alt_client and not bot.alt_client.is_closed():
                await bot.alt_client.close()
            await bot.bot.close()

if __name__ == "__main__":
    asyncio.run(main())
