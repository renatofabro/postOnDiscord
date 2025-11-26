import requests
import json

def send_discord_message(webhook_url=None, bot_token=None, channel_id=None, message_content="",
                         embeds=None, username=None, avatar_url=None, tts=False):
    """
    Função para enviar mensagem para um canal específico no Discord.

    Suporta dois métodos:
    1. Webhook (mais simples, recomendado para a maioria dos casos)
    2. Bot com token (mais recursos, requer configuração de bot)

    Args:
        webhook_url (str, opcional): URL do webhook do Discord. Use este OU bot_token+channel_id.
        bot_token (str, opcional): Token do bot do Discord.
        channel_id (str, opcional): ID do canal para onde enviar a mensagem quando usar bot_token.
        message_content (str): Conteúdo da mensagem a ser enviada.
        embeds (list, opcional): Lista de objetos embed para mensagens avançadas.
        username (str, opcional): Nome para substituir ao usar webhook.
        avatar_url (str, opcional): URL do avatar para substituir ao usar webhook.
        tts (bool, opcional): Se a mensagem deve ser lida por text-to-speech.

    Returns:
        dict: Resposta da API do Discord em formato JSON

    Raises:
        ValueError: Se nem webhook_url ou (bot_token e channel_id) forem fornecidos
        Exception: Se a requisição falhar
    """
    # Verificar se temos pelo menos um método válido
    if not webhook_url and not (bot_token and channel_id):
        raise ValueError("Você deve fornecer um webhook_url OU um bot_token com channel_id")

    # Preparar o conteúdo da mensagem
    payload = {}

    if message_content:
        payload["content"] = message_content

    if embeds:
        payload["embeds"] = embeds

    if tts:
        payload["tts"] = True

    # Método 1: Usando webhook (mais simples)
    if webhook_url:
        if username:
            payload["username"] = username
        if avatar_url:
            payload["avatar_url"] = avatar_url

        headers = {
            "Content-Type": "application/json"
        }

        response = requests.post(webhook_url, data=json.dumps(payload), headers=headers)

    # Método 2: Usando bot com token (mais recursos)
    else:
        url = f"https://discord.com/api/v10/channels/{channel_id}/messages"

        headers = {
            "Authorization": f"Bot {bot_token}",
            "Content-Type": "application/json"
        }

        response = requests.post(url, data=json.dumps(payload), headers=headers)

    # Verificar se a requisição foi bem-sucedida
    if response.status_code >= 200 and response.status_code < 300:
        print(f"Mensagem enviada com sucesso! Status code: {response.status_code}")
        return response.json() if response.text else {"status": "success"}
    else:
        error_message = f"Erro ao enviar mensagem: Status code {response.status_code}"
        try:
            error_data = response.json()
            error_message += f" - {error_data.get('message', '')}"
        except:
            pass

        raise Exception(error_message)

def notice(message_content=''):
    webhook_url = "https://discord.com/api/webhooks/123/aBcDeFgHiJkLmNoPqRsTuVwXyZ"

    # Exemplo de mensagem simples
    rn = send_discord_message(
        webhook_url=webhook_url,
        message_content=message_content,
        username="INFO",
        avatar_url="./media/kopetestatusmessage.png"
    )

def alert(message_content=''):
    webhook_url = "https://discord.com/api/webhooks/123/aBcDeFgHiJkLmNoPqRsTuVwXyZ"

    # Exemplo de mensagem simples
    send_discord_message(
        webhook_url=webhook_url,
        message_content=message_content,
        username="ALERT",
        avatar_url="./media/alert.png"
    )

def error(message_content=''):
    webhook_url = "https://discord.com/api/webhooks/123/aBcDeFgHiJkLmNoPqRsTuVwXyZ"

    # Exemplo de mensagem simples
    send_discord_message(
        webhook_url=webhook_url,
        message_content=message_content,
        username="ERROR",
        avatar_url="./media/falha-big.png"
    )

def details(message_content='', embeds=None):
    webhook_url = "https://discord.com/api/webhooks/123/aBcDeFgHiJkLmNoPqRsTuVwXyZ"

    # Exemplo com embed (mensagem rica)
    """ embeds = [{
        "title": "Status do Sistema",
        "description": "Todos os serviços estão funcionando normalmente",
        "color": 3066993,  # Verde
        "fields": [
            {
                "name": "Uptime",
                "value": "99.9%",
                "inline": True
            },
            {
                "name": "Resposta",
                "value": "120ms",
                "inline": True
            }
        ],
        "footer": {
            "text": "Monitor de Serviços"
        },
        "timestamp": "2023-04-15T19:30:00Z"
    }] """
    if embeds is not None:
        send_discord_message(
            webhook_url=webhook_url,
            embeds=embeds,
            username="DETAILS"
        )
