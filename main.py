
import os
import json
import time
import urllib.request
import urllib.parse

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Falta configurar TELEGRAM_BOT_TOKEN")

API = f"https://api.telegram.org/bot{TOKEN}/"

wins = 0
losses = 0
draws = 0

def telegram(method, data=None):
    url = API + method
    payload = urllib.parse.urlencode(data or {}).encode()
    request = urllib.request.Request(url, data=payload)
    with urllib.request.urlopen(request, timeout=40) as response:
        return json.loads(response.read().decode())

def send(chat_id, message):
    telegram("sendMessage", {
        "chat_id": chat_id,
        "text": message
    })

def handle(chat_id, text):
    global wins, losses, draws

    command = text.strip().lower().split()[0]

    if command == "/start":
        send(chat_id,
            "👋 Bienvenido a APEX AI TRADING\n\n"
            "Sistema de análisis para opciones binarias de Quotex.\n\n"
            "Comandos disponibles:\n"
            "/estado - Estado del sistema\n"
            "/senales - Consultar señales\n"
            "/activos - Tipos de activos\n"
            "/estadisticas - Resultados registrados\n"
            "/win - Registrar victoria\n"
            "/loss - Registrar pérdida\n"
            "/draw - Registrar empate"
        )

    elif command == "/estado":
        send(chat_id,
            "🤖 APEX AI TRADING\n\n"
            "Sistema: ACTIVO\n"
            "Mercado: Opciones binarias\n"
            "Plataforma: Quotex\n"
            "Análisis: En desarrollo\n"
            "Datos de mercado: No conectados"
        )

    elif command == "/senales":
        send(chat_id,
            "📊 APEX AI - ANÁLISIS\n\n"
            "Todavía no hay señales disponibles.\n"
            "El motor necesita una fuente de cotizaciones "
            "verificada antes de analizar CALL o PUT.\n\n"
            "No se generan señales inventadas."
        )

    elif command == "/activos":
        send(chat_id,
            "📈 ACTIVOS APEX\n\n"
            "Mercados previstos:\n"
            "• Pares normales de Quotex\n"
            "• Pares OTC de Quotex\n\n"
            "La disponibilidad se verificará antes "
            "de habilitar cada activo."
        )

    elif command == "/estadisticas":
        total = wins + losses + draws
        effectiveness = (wins / total * 100) if total else 0
        send(chat_id,
            "📊 ESTADÍSTICAS APEX\n\n"
            f"WIN: {wins}\n"
            f"LOSS: {losses}\n"
            f"DRAW: {draws}\n"
            f"Total: {total}\n"
            f"Efectividad: {effectiveness:.1f}%\n\n"
            "Registro temporal: se reinicia al reiniciar el bot."
        )

    elif command == "/win":
        wins += 1
        send(chat_id, "✅ WIN registrado.")

    elif command == "/loss":
        losses += 1
        send(chat_id, "❌ LOSS registrado.")

    elif command == "/draw":
        draws += 1
        send(chat_id, "➖ DRAW registrado.")

    else:
        send(chat_id, "Comando no reconocido. Escribe /start.")

def main():
    print("APEX AI TRADING iniciado.")
    offset = None

    while True:
        try:
            data = {"timeout": 30}
            if offset is not None:
                data["offset"] = offset

            result = telegram("getUpdates", data)

            for update in result.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat = message.get("chat", {})
                text = message.get("text", "")

                if chat and text:
                    handle(chat["id"], text)

        except Exception as error:
            print("Error:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
