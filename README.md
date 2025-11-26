# POC - Envio de Mensagens para Discord

## 📋 Descrição

Esta é uma Proof of Concept (POC) que demonstra como enviar mensagens para o Discord de forma programática usando Python. O projeto oferece uma biblioteca simples e reutilizável para integração com Discord através de webhooks ou bot tokens.

## 🎯 Funcionalidades

O módulo `main.py` oferece diferentes níveis de notificação:

- **notice()** - Mensagens informativas
- **alert()** - Alertas importantes
- **error()** - Notificações de erro
- **details()** - Mensagens detalhadas com suporte a embeds ricos

## 🚀 Como Funciona

### Métodos de Envio

A POC suporta dois métodos de envio de mensagens:

#### 1. **Webhook (Recomendado)**
Método mais simples, ideal para a maioria dos casos. Não requer configuração de bot.

```python
send_discord_message(
    webhook_url="https://discord.com/api/webhooks/SEU_WEBHOOK_ID/SEU_TOKEN",
    message_content="Sua mensagem aqui"
)
```

**Como obter um webhook:**
1. Acesse as configurações do seu canal no Discord
2. Vá em "Integrações" → "Webhooks"
3. Clique em "Criar Webhook"
4. Copie a URL do webhook

#### 2. **Bot Token**
Oferece mais recursos e controle, mas requer configuração de um bot no Discord Developer Portal.

```python
send_discord_message(
    bot_token="SEU_BOT_TOKEN",
    channel_id="ID_DO_CANAL",
    message_content="Sua mensagem aqui"
)
```

## 📦 Instalação

### Dependências

```bash
pip install requests
```

### Configuração

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/postOnDiscord.git
cd postOnDiscord
```

2. Configure seu webhook URL nas funções (substitua o placeholder):
```python
webhook_url = "https://discord.com/api/webhooks/SEU_ID/SEU_TOKEN"
```

## 💡 Exemplos de Uso

### Mensagem Informativa

```python
from main import notice

notice("Sistema iniciado com sucesso!")
```

### Alerta

```python
from main import alert

alert("⚠️ Uso de memória em 85%")
```

### Erro

```python
from main import error

error("❌ Falha ao conectar ao banco de dados")
```

### Mensagem Detalhada com Embed

```python
from main import details

embeds = [{
    "title": "Status do Sistema",
    "description": "Todos os serviços estão funcionando normalmente",
    "color": 3066993,  # Verde (#2ECC71)
    "fields": [
        {
            "name": "Uptime",
            "value": "99.9%",
            "inline": True
        },
        {
            "name": "Tempo de Resposta",
            "value": "120ms",
            "inline": True
        }
    ],
    "footer": {
        "text": "Monitor de Serviços"
    },
    "timestamp": "2023-04-15T19:30:00Z"
}]

details(embeds=embeds)
```

### Uso Direto da Função Principal

```python
from main import send_discord_message

# Com webhook
send_discord_message(
    webhook_url="https://discord.com/api/webhooks/123/abc",
    message_content="Mensagem customizada",
    username="Meu Bot",
    avatar_url="https://exemplo.com/avatar.png"
)

# Com bot token
send_discord_message(
    bot_token="MTIzNDU2Nzg5MDEyMzQ1Njc4OQ.GaBcDe.FgHiJkLmNoPqRsTuVwXyZ",
    channel_id="123456789012345678",
    message_content="Mensagem via bot"
)
```

## 🎨 Cores para Embeds

Algumas cores úteis para embeds (valores decimais):

- 🔴 Vermelho (Erro): `15158332` (#E74C3C)
- 🟢 Verde (Sucesso): `3066993` (#2ECC71)
- 🟡 Amarelo (Aviso): `16776960` (#FFFF00)
- 🔵 Azul (Info): `3447003` (#3498DB)
- 🟣 Roxo: `10181046` (#9B59B6)

## 📝 Parâmetros Disponíveis

### send_discord_message()

| Parâmetro | Tipo | Obrigatório | Descrição |
|-----------|------|-------------|-----------|
| `webhook_url` | str | Condicional* | URL do webhook do Discord |
| `bot_token` | str | Condicional* | Token do bot do Discord |
| `channel_id` | str | Condicional* | ID do canal (usado com bot_token) |
| `message_content` | str | Não | Conteúdo da mensagem |
| `embeds` | list | Não | Lista de objetos embed |
| `username` | str | Não | Nome customizado (apenas webhook) |
| `avatar_url` | str | Não | Avatar customizado (apenas webhook) |
| `tts` | bool | Não | Text-to-speech (padrão: False) |

\* Você deve fornecer `webhook_url` OU (`bot_token` + `channel_id`)

## 🔒 Segurança

⚠️ **IMPORTANTE:**
- Nunca compartilhe ou commit seus tokens/webhooks reais no código
- Use variáveis de ambiente para armazenar credenciais:

```python
import os

webhook_url = os.getenv('DISCORD_WEBHOOK_URL')
bot_token = os.getenv('DISCORD_BOT_TOKEN')
```

- Adicione `.env` ao seu `.gitignore`

## 🛠️ Casos de Uso

Esta POC pode ser útil para:

- ✅ Monitoramento de sistemas e alertas
- ✅ Notificações de CI/CD
- ✅ Logs de aplicações
- ✅ Integração com scripts de automação
- ✅ Alertas de segurança
- ✅ Status de backups
- ✅ Notificações de eventos em aplicações web

## 📄 Estrutura do Projeto

```
postOnDiscord/
├── main.py          # Módulo principal com funções de envio
├── README.md        # Documentação
└── media/           # Imagens para avatares (opcional)
    ├── kopetestatusmessage.png
    ├── alert.png
    └── falha-big.png
```

## 🤝 Contribuindo

Esta é uma POC para demonstração. Sinta-se livre para:
- Fazer fork do projeto
- Criar issues com sugestões
- Enviar pull requests com melhorias

## 📜 Licença

Este projeto é uma POC (Proof of Concept) para fins educacionais e de demonstração.

## 🔗 Links Úteis

- [Discord Developer Portal](https://discord.com/developers/applications)
- [Discord Webhook Guide](https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks)
- [Discord API Documentation](https://discord.com/developers/docs/intro)
- [Discord Embed Visualizer](https://leovoel.github.io/embed-visualizer/)
