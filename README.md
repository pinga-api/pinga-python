# pinga

SDK oficial em Python da [Pinga](https://pinga.api.br), API de email transacional.

- **Python 3.10+**, com cliente **síncrono** (`Pinga`) e **assíncrono** (`AsyncPinga`) sobre `httpx`, a única dependência.
- Tipagem completa (`py.typed`): parâmetros e respostas são `TypedDict` gerados do
  [contrato público](https://docs.pinga.api.br/openapi-public.json).
- Idempotência, retentativa, paginação, erros tipados e verificação de webhook já resolvidos.

> Versão `0.x`: a superfície pode mudar entre versões menores até o contrato da API estabilizar.

## Instalação

```bash
pip install pinga
# ou
uv add pinga
```

## Primeiro envio

Você precisa de uma API key (painel → **Configurações → API keys**), de um domínio remetente
verificado e de um template publicado. O [início rápido](https://docs.pinga.api.br/inicio-rapido)
cobre os três passos.

```bash
export PINGA_API_KEY="pg_live_..."
```

```python
from pinga import Pinga

pinga = Pinga()  # lê PINGA_API_KEY do ambiente
pedido_id = 8412  # o identificador do pedido no seu sistema

sent = pinga.emails.send(
    {
        "template": {"slug": "resgate_de_brinde"},
        "recipient": {"email": "ana@exemplo.com.br", "name": "Ana"},
        "variables": {"nome": "Ana", "brinde": "camiseta tamanho M"},
        "category": "transactional",
    },
    idempotency_key=f"pedido-{pedido_id}",
)
print(sent["delivery_id"])
```

O envio é assíncrono: a resposta (`202`) diz que a Pinga aceitou o trabalho, não que o email chegou.

Envio com HTML direto, sem template:

```python
pinga.emails.send(
    {
        "from": {"address": "no-reply@suaempresa.com.br", "name": "Sua Empresa"},
        "to": {"address": "ana@exemplo.com.br"},
        "subject": "Seu recibo",
        "html": "<p>Obrigado pela compra.</p>",
        "category": "transactional",
    }
)
```

### Assíncrono

```python
import asyncio
from pinga import AsyncPinga


async def main() -> None:
    async with AsyncPinga() as pinga:
        sent = await pinga.emails.send(
            {
                "template": {"slug": "resgate_de_brinde"},
                "recipient": {"email": "ana@exemplo.com.br", "name": "Ana"},
                "variables": {"nome": "Ana", "brinde": "camiseta tamanho M"},
                "category": "transactional",
            },
            idempotency_key="pedido-8412-recibo",
        )
        print(sent["delivery_id"])
        async for delivery in pinga.deliveries.list({"status": "bounced"}):
            print(delivery["id"])


asyncio.run(main())
```

`AsyncPinga` tem a mesma superfície de `Pinga`: cada chamada vira `await`, e cada listagem aceita
`await` (primeira página) e `async for` (todos os itens).

### Validar o endereço no cadastro

`emails.validate` confere um endereço com as mesmas regras que o envio aplica, sem enviar nem gravar
nada. Use no cadastro, antes de salvar o email do seu usuário:

```python
from pinga import Pinga

pinga = Pinga()

validation = pinga.emails.validate("ana@exemplo.com.br")
if validation["result"] == "undeliverable":
    if validation.get("suggestion"):
        print(f"Você quis dizer {validation['suggestion']}?")  # ex.: ana@gmial.com → ana@gmail.com
    else:
        print("Este email não pode receber mensagens. Confira o endereço.")
```

`result` é `deliverable`, `undeliverable` ou `unknown`, e `reason` diz o motivo da recusa
(`invalid_syntax`, `likely_typo`, `undeliverable_domain`). Endereço recusável é retorno normal, não
exceção: só pedido malformado (email vazio) vira `PingaError` `422`. Trate `unknown` como aceito e
valor novo com tolerância, porque a API pode acrescentar outros.

## Recursos

| Recurso | Métodos |
|---|---|
| `pinga.emails` | `send`, `validate` |
| `pinga.notifications` | `create`, `list`, `get`, `update`, `delete`, `trigger` |
| `pinga.templates` | `create`, `list`, `get`, `get_by_slug`, `update`, `delete`, `deletion_preflight`, `list_versions`, `publish`, `discard_draft`, `archive`, `unarchive`, `preview`, `diff_version`, `restore_version`, `export`, `export_version`, `import_` |
| `pinga.deliveries` | `list`, `get`, `resend`, `list_webhook_attempts` |
| `pinga.webhooks` | `create`, `list`, `get`, `update`, `delete`, `rotate_secret`, `test`, `list_attempts`, `reactivate`, `replay_failed`, `verify_signature`, `construct_event` |
| `pinga.suppressions` | `create`, `list`, `delete` |

São as 43 operações do núcleo transacional, as mesmas do SDK TypeScript (`@pinga/sdk`). Os nomes
dos campos são os do wire, em `snake_case`, iguais aos da
[referência da API](https://docs.pinga.api.br/referencia/envio/emails/post). Campanhas, listas de
contatos, segmentos e domínios remetentes entram numa versão seguinte.

```python
# Dispara um tipo de notificação
pinga.notifications.trigger(
    "resgate_de_brinde",
    {"recipient": {"email": "ana@exemplo.com.br", "name": "Ana"}, "variables": {"nome": "Ana"}},
)

# Template: update grava rascunho, publish promove à próxima versão
template_id = pinga.templates.get_by_slug("resgate_de_brinde")["id"]
pinga.templates.update(template_id, {"subject": "Seu brinde chegou, {{ nome }}"})
pinga.templates.publish(template_id, {"change_summary": "novo assunto"})

# Status de uma entrega
delivery = pinga.deliveries.get(sent["delivery_id"])
```

## Paginação

Toda listagem devolve uma página. Iterar sobre ela percorre todos os itens, e o SDK busca as
páginas seguintes por `next_cursor` sob demanda.

```python
# Todos os bounces, página a página
for delivery in pinga.deliveries.list({"status": "bounced", "limit": 100}):
    print(delivery["id"])

# Controle manual
page = pinga.templates.list({"limit": 20})
while page.has_next_page():
    page = page.next_page()
```

O cursor é opaco: guarde e reenvie `next_cursor` como está (`list({"cursor": cursor})`).

## Webhooks

Verifique a assinatura com o **corpo bruto** da requisição, antes de interpretar o JSON:

```python
# Flask (pip install flask)
import os

from flask import Flask, request

from pinga import PingaWebhookVerificationError, construct_webhook_event

app = Flask(__name__)


@app.post("/webhooks/pinga")
def pinga_webhook():
    try:
        event = construct_webhook_event(
            payload=request.get_data(),
            signature=request.headers.get("X-Webhook-Signature"),
            secret=os.environ["PINGA_WEBHOOK_SECRET"],
        )
    except PingaWebhookVerificationError:
        return "", 400
    if event["type"] == "email.bounced":
        ...
    return "", 204
```

- a comparação é em tempo constante (`hmac.compare_digest`);
- assinatura com mais de 5 minutos de diferença do relógio local é recusada (`tolerance_seconds` muda);
- durante a rotação do segredo, passe os dois: `secret=[novo, antigo]`. A rotação vale na entrega
  seguinte, sem janela de graça no servidor;
- `verify_webhook_signature(...)` devolve `True`/`False` em vez de lançar.

No FastAPI, use `await request.body()`; no Django, `request.body`.

## Configuração

```python
pinga = Pinga(
    api_key="pg_live_...",  # padrão: PINGA_API_KEY
    base_url="https://api.pinga.api.br",  # padrão; ou PINGA_BASE_URL
    max_retries=2,  # retentativas automáticas por chamada
    timeout=30.0,  # segundos, por tentativa
)
```

Toda chamada aceita os argumentos nomeados `max_retries`, `timeout` e `extra_headers`, e as
operações idempotentes aceitam também `idempotency_key`. Para proxy ou transporte próprio, passe
`http_client=httpx.Client(...)` (ou `httpx.AsyncClient` no `AsyncPinga`). Use o cliente como
gerenciador de contexto (`with Pinga() as pinga:`) ou chame `close()` ao terminar.

## Idempotência

As operações que a API protege com `Idempotency-Key` (envio, criação de template, publicação e
outras) sempre saem com uma chave:

- passe `idempotency_key` para usar a sua. É o recomendado: uma chave derivada do seu domínio
  (`pedido-8412-recibo`) protege também contra o seu próprio processo reenviar;
- sem ela, o SDK gera uma por chamada e **reaproveita a mesma em todas as retentativas**. Uma
  retentativa automática nunca vira um segundo email.

## Retentativas

O SDK retenta sozinho, até `max_retries` vezes:

- `429`, respeitando o `Retry-After`;
- `5xx` e falha de rede, com backoff exponencial e jitter;
- `409` de "requisição com esta chave em andamento".

Só operação idempotente é retentada: `GET`, ou escrita que leva `Idempotency-Key`. Uma escrita sem
chave falha na primeira tentativa, e a decisão de repetir fica com você.

## Erros

Toda falha é um `PingaError`. A API responde erros em
[Problem Details](https://docs.pinga.api.br/convencoes), e o SDK expõe os campos:

```python
from pinga import PingaError

try:
    pinga.emails.send({"template": {"slug": "boas_vindas"}, "recipient": {"email": "ana@exemplo.com.br"}})
except PingaError as error:
    error.type  # URI estável, ex.: "https://pinga.api.br/errors/validation" — use este para lógica
    error.status  # 422
    error.title  # texto para humanos
    error.detail
    error.trace_id  # mande junto ao pedir suporte
    error.errors  # validação: campo → mensagens
    error.variable_errors  # variáveis de template ausentes ou inválidas
    raise
```

Erros que nascem no SDK, sem resposta da API, têm `status` `0` e `type` em `SdkErrorType`:
`connection_error`, `timeout` e `invalid_response`.

A API key nunca aparece em mensagem de erro nem no `repr` do cliente.

## Compatibilidade

A API pode acrescentar campos a qualquer momento. O SDK não valida respostas contra um schema
fechado: as respostas são o JSON da API como `dict`, e campo desconhecido é preservado, nunca erro.

## Segurança

A postura da Pinga quanto à criptografia pós-quântica (TLS, assinaturas de webhook, roadmap) está
em [docs.pinga.api.br/docs](https://docs.pinga.api.br/docs).

## Desenvolvimento

```bash
uv sync
uv run pytest                              # testes unitários
uv run pytest tests/smoke                  # smoke de integração (ver tests/smoke/test_smoke.py)
uv run python scripts/check_coverage.py    # gate de cobertura SDK × contrato
uv run mypy && uv run ruff check .
uv build
uv run python scripts/sync_contract.py && uv run python scripts/generate_types.py  # contrato novo
```

Os recursos assíncronos (`src/pinga/resources/_async.py`) saem dos síncronos por
`scripts/generate_async.py`: edite `_sync.py` e regenere. Os tipos em `src/pinga/_generated.py` saem
do contrato vendorizado em `openapi/openapi-public.json`. Os dois são commitados e o CI confere que
estão em dia. O cliente é escrito à mão.

### Gate de cobertura SDK × contrato

`scripts/check_coverage.py` compara o registro de operações do SDK (`src/pinga/_operations.py`) com
o `openapi-public.json`. Falha quando:

- uma operação das tags em `sdk-coverage.json` não tem método no SDK;
- um método aponta para uma operação que não existe mais, ou que mudou de método, path ou
  exigência de `Idempotency-Key`;
- uma entrada do registro não é chamada por nenhum método;
- uma exclusão está vencida ou sem motivo.

Para deixar uma operação do escopo de fora, acrescente `{ "operationId": "...", "reason": "..." }`
em `exclusions`. O workflow `contract-drift` roda o mesmo gate, todo dia útil, contra o contrato
publicado em `https://docs.pinga.api.br/openapi-public.json`.

### Publicação

O workflow `publish` publica no PyPI quando um release `v<versão>` é publicado no GitHub, por
[Trusted Publishing](https://docs.pypi.org/trusted-publishers/) (OIDC), sem token de longa duração.

## Licença

MIT
