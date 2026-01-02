from telethon.sync import TelegramClient
from telethon import events
from funcions import getcards
import os
import csv

# ================== TELEGRAM API ==================
api_id = 35920123
api_hash = 'e7932dd886411ca105c2e533eb240fc1'

# ================== OUTPUT CHANNELS ==================
scarscapper = "@buik81981"   # normal output
vipscrapper = "@vip82889"    # (မသုံးသေး)

# ================== INPUT CHANNELS ==================
chats = [
    '@thecardernik',
    '@approveccigcc',
    '@Warnisx_cc_Scrapper',
    '@BitchScrV5',
    2262244580,   # Pvt channel ID (Lawliet SCR)
]

# ================== CONTROL ==================
is_active = True

# ================== CLIENT ==================
with TelegramClient('session_name', api_id, api_hash) as client:

    @client.on(events.NewMessage(chats=chats))
    async def handle_message(event):
        if not is_active:
            return

        text_raw = event.raw_text
        if not text_raw:
            return

        # ===== DEBUG (မလိုရင် ဖျက်လို့ရ) =====
        print("📩 New message from:", event.chat_id)
        print("TEXT:", text_raw[:80])

        # ===== GET CARD =====
        cards = getcards(text_raw)
        if not cards:
            print("No se encontraron tarjetas")
            return

        cc, mes, ano, cvv = cards

        # ===== BIN LOOKUP =====
        scheme = types = brand = bank_name = country = "UNKNOWN"
        emoji = ""
        found = False

        try:
            with open('binsList/ranges.csv', mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row.get('number') == cc[:6]:
                        scheme = row.get('vendor', 'UNKNOWN').upper()
                        types = row.get('type', 'UNKNOWN').upper()
                        brand = row.get('level', 'UNKNOWN').upper()
                        bank_name = row.get('bank_name', 'UNKNOWN').upper()
                        country = row.get('country', 'UNKNOWN').upper()
                        emoji = row.get('flag', '')
                        found = True
                        break

            if not found:
                print("No se encontraron datos en el archivo CSV para este BIN:", cc[:6])

        except FileNotFoundError:
            print("Archivo CSV no encontrado: binsList/ranges.csv")

        # ===== SAVE TO FILE =====
        path = os.path.dirname(os.path.abspath(__file__))
        with open(f"{path}/cards.txt", "a") as f:
            f.write(f"{cc}|{mes}|{ano}|{cvv}\n")

        # ===== MESSAGE FORMAT =====
        message = f"""
<b>Scrapper By:</b> @buik100

<b>CARD :</b> <code>{cc}|{mes}|{ano}|{cvv}</code>

<b>INFO:</b> <i>{scheme} - {types} - {brand}</i>
<b>BIN:</b> <code>{cc[:6]}</code>
<b>BANK:</b> {bank_name}
<b>COUNTRY:</b> {country} {emoji}

╔══════════ Extra ═════════╗
╠ <code>{cc[:12]}xxxx|{mes}|{ano}|xxx</code>
╚═══════════════════════╝
"""

        # ===== SEND =====
        await client.send_message(scarscapper, message, parse_mode='html')

    # ================== RUN ==================
    client.run_until_disconnected()