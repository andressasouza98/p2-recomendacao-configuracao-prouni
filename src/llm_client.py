"""Cliente modular para o SDK oficial google-genai com telemetria separada e logs seguros (LGPD)."""

import os
import time
from typing import Any

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

# Carrega variáveis do arquivo .env local
load_dotenv()


def obter_cliente_e_modelo() -> tuple[genai.Client, str]:
    """Inicializa o cliente Gemini a partir do .env sem expor a chave."""
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()

    if not api_key or api_key.strip() in {"", "sua_chave_aqui"}:
        raise ValueError(
            "GEMINI_API_KEY não configurada. Copie .env.example para .env e insira sua chave local."
        )

    client = genai.Client(api_key=api_key.strip())
    return client, model


def _classificar_erro(exc: Exception) -> str:
    """Classifica erros comuns da API de forma legível e sem vazar credenciais."""
    msg = str(exc)
    msg_upper = msg.upper()

    if "API_KEY_INVALID" in msg_upper or "401" in msg_upper or "403" in msg_upper:
        return "erro_autenticacao"
    if "429" in msg_upper or "RESOURCE_EXHAUSTED" in msg_upper or "QUOTA" in msg_upper:
        return "erro_quota_429"
    if "503" in msg_upper or "UNAVAILABLE" in msg_upper:
        return "erro_indisponivel_503"
    if "TIMEOUT" in msg_upper or "DEADLINE_EXCEEDED" in msg_upper:
        return "erro_timeout"
    return "erro_api"


def gerar_resposta(
    pergunta: str,
    system_prompt: str,
    config: dict[str, Any],
    client: genai.Client | None = None,
    model_override: str | None = None,
) -> dict[str, Any]:
    """Executa uma chamada única ao LLM usando os parâmetros do YAML e mede latência e tokens separadamente."""
    if client is None:
        client, env_model = obter_cliente_e_modelo()
    else:
        env_model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()

    model = model_override or config.get("model") or env_model
    gen_params = config.get("generation_params", {})

    generation_config = types.GenerateContentConfig(
        system_instruction=system_prompt,
        temperature=gen_params.get("temperature"),
        top_p=gen_params.get("top_p"),
        max_output_tokens=gen_params.get("max_output_tokens"),
    )

    inicio = time.perf_counter()
    try:
        response = client.models.generate_content(
            model=model,
            contents=pergunta,
            config=generation_config,
        )
        latencia_ms = round((time.perf_counter() - inicio) * 1000, 2)

        texto_resposta = response.text if getattr(response, "text", None) is not None else ""
        usage = getattr(response, "usage_metadata", None)

        prompt_tokens = getattr(usage, "prompt_token_count", None) if usage else None
        output_tokens = getattr(usage, "candidates_token_count", None) if usage else None
        total_tokens = getattr(usage, "total_token_count", None) if usage else None

        # Indicador alternativo caso a API não retorne algum campo de tokens
        indicador_alternativo_chars = None
        if prompt_tokens is None or output_tokens is None:
            indicador_alternativo_chars = {
                "entrada_chars": len(system_prompt) + len(pergunta),
                "saida_chars": len(texto_resposta),
            }

        return {
            "status": "ok",
            "erro": None,
            "erro_tipo": None,
            "modelo": model,
            "resposta": texto_resposta.strip(),
            "latencia_ms": latencia_ms,
            "prompt_tokens": prompt_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "indicador_alternativo_chars": indicador_alternativo_chars,
        }

    except (errors.APIError, TimeoutError, Exception) as exc:
        latencia_ms = round((time.perf_counter() - inicio) * 1000, 2)
        erro_tipo = _classificar_erro(exc)
        return {
            "status": "erro",
            "erro": f"{erro_tipo}: {type(exc).__name__}",
            "erro_tipo": erro_tipo,
            "modelo": model,
            "resposta": "",
            "latencia_ms": latencia_ms,
            "prompt_tokens": None,
            "output_tokens": None,
            "total_tokens": None,
            "indicador_alternativo_chars": {
                "entrada_chars": len(system_prompt) + len(pergunta),
                "saida_chars": 0,
            },
        }
