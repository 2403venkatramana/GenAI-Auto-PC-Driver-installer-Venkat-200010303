
from typing import Any, Dict, List
from .provider import GenAIProvider
from ..config import settings
import json, os
import requests

class AzureOpenAIProvider(GenAIProvider):
    """Minimal Azure OpenAI chat completion wrapper.
    Requires env vars set in .env and network connectivity.
    """
    def _request(self, system: str, user: str) -> Dict[str, Any]:
        url = f"{settings.azure_openai_endpoint}/openai/deployments/{settings.azure_openai_deployment}/chat/completions?api-version={settings.azure_openai_api_version}"
        headers = {
            'Content-Type': 'application/json',
            'api-key': settings.azure_openai_api_key
        }
        payload = {
            'messages': [
                {'role': 'system', 'content': system},
                {'role': 'user', 'content': user}
            ],
            'temperature': 0.2,
            'response_format': {'type': 'json_object'}
        }
        resp = requests.post(url, headers=headers, json=payload, timeout=60)
        resp.raise_for_status()
        return resp.json()

    def chat(self, message: str, context: Dict[str, Any]) -> str:
        system = context.get('system_prompt', 'You are a helpful assistant.')
        data = self._request(system, message)
        try:
            return data['choices'][0]['message']['content']
        except Exception:
            return json.dumps({'error': 'No content'})

    def suggest_actions(self, message: str, devices: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        system = ("You propose driver management actions based on user intent and available devices. "
                  "Return a JSON array of actions with fields: action (scan|update|install_inf), device_instance_id, class, vendor, notes, inf_path (optional).")
        user = json.dumps({'message': message, 'devices': devices})
        data = self._request(system, user)
        content = data['choices'][0]['message']['content']
        try:
            parsed = json.loads(content)
            if isinstance(parsed, list):
                return parsed
            return [parsed]
        except Exception:
            return [{'action': 'scan', 'notes': 'Fallback to scan'}]
