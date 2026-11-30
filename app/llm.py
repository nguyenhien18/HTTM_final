"""Bounded Ollama tools. Every fallback is explicit; no simulated LLM output."""
from threading import BoundedSemaphore
import json

import httpx
import numpy as np

from . import settings


class LLMUnavailable(RuntimeError):
    pass


def validate_output(value, schema):
    """Validate the small JSON-schema subset used by all local tool contracts."""
    kind = schema.get('type')
    valid = {'object': isinstance(value, dict), 'array': isinstance(value, list),
             'string': isinstance(value, str), 'boolean': type(value) is bool}
    if kind in valid and not valid[kind]:
        raise LLMUnavailable('Đầu ra mô hình sai kiểu dữ liệu theo schema.')
    if 'enum' in schema and value not in schema['enum']:
        raise LLMUnavailable('Đầu ra mô hình ngoài miền cho phép.')
    if kind == 'object':
        properties = schema.get('properties', {})
        if set(schema.get('required', [])) - value.keys() or (schema.get('additionalProperties') is False and value.keys() - properties.keys()):
            raise LLMUnavailable('Đầu ra mô hình thiếu hoặc thừa trường.')
        for key, item in value.items():
            if key in properties:
                validate_output(item, properties[key])
    if kind == 'array':
        if not schema.get('minItems', 0) <= len(value) <= schema.get('maxItems', 1000):
            raise LLMUnavailable('Số phần tử đầu ra không hợp lệ.')
        for item in value:
            validate_output(item, schema.get('items', {}))


class Ollama:
    def __init__(self, provider=None, base_url=None, chat_model=None, embed_model=None):
        self.provider = provider or settings.LLM_PROVIDER
        self.base_url = base_url or settings.OLLAMA_URL
        self.chat_model = chat_model or settings.CHAT_MODEL
        self.embed_model = embed_model or settings.EMBED_MODEL
        self.gate = BoundedSemaphore(1)
        self.models = set()
        self.error = None
        if self.provider not in {'off', 'auto', 'ollama'}:
            raise ValueError('LLM_PROVIDER phải là off, auto hoặc ollama.')
        if self.provider != 'off':
            self.refresh()

    def refresh(self):
        try:
            with httpx.Client(timeout=2, trust_env=False) as client:
                response = client.get(self.base_url + '/api/tags')
                response.raise_for_status()
                self.models = {row['name'] for row in response.json().get('models', [])}
            self.error = None
        except (httpx.HTTPError, ValueError, KeyError):
            self.models = set()
            self.error = 'Không kết nối được Ollama. Dùng câu trả lời trích đoạn có nguồn.'

    def has(self, name):
        return name in self.models or name + ':latest' in self.models

    def status(self):
        return {'provider': self.provider, 'connected': bool(self.models),
                'chat_model': self.chat_model, 'chat_ready': self.has(self.chat_model),
                'embedding_model': self.embed_model, 'embedding_ready': self.has(self.embed_model),
                'fallback': 'extractive', 'error': self.error}

    def _post(self, path, payload, timeout=None):
        if not self.gate.acquire(timeout=1):
            raise LLMUnavailable('Ollama đang xử lý yêu cầu khác.')
        try:
            with httpx.Client(timeout=timeout or settings.LLM_TIMEOUT, trust_env=False) as client:
                response = client.post(self.base_url + path, json=payload)
                response.raise_for_status()
                return response.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise LLMUnavailable('Dịch vụ mô hình không trả kết quả hợp lệ.') from exc
        finally:
            self.gate.release()

    def chat(self, system, user, schema=None, max_tokens=650):
        if self.provider == 'off' or not self.has(self.chat_model):
            raise LLMUnavailable('Mô hình hội thoại chưa sẵn sàng.')
        payload = {'model': self.chat_model, 'stream': False, 'keep_alive': '5m',
                   'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}],
                   'options': {'temperature': 0, 'num_predict': max_tokens, 'num_ctx': 4096}}
        if schema:
            payload['format'] = schema
        data = self._post('/api/chat', payload)
        content = data.get('message', {}).get('content', '')
        if not isinstance(content, str) or not content.strip():
            raise LLMUnavailable('Mô hình trả nội dung rỗng.')
        try:
            value = json.loads(content) if schema else content.strip()
        except ValueError as exc:
            raise LLMUnavailable('Mô hình không trả JSON hợp lệ.') from exc
        if schema and not isinstance(value, dict):
            raise LLMUnavailable('Mô hình không trả đối tượng JSON hợp lệ.')
        if schema:
            validate_output(value, schema)
        return value, {'provider': 'ollama', 'model': self.chat_model,
                       'input_tokens': data.get('prompt_eval_count', 0),
                       'output_tokens': data.get('eval_count', 0),
                       'duration_ms': round(data.get('total_duration', 0) / 1e6, 2)}

    def embed(self, texts):
        if self.provider == 'off' or not self.has(self.embed_model):
            raise LLMUnavailable('Mô hình embedding chưa sẵn sàng.')
        data = self._post('/api/embed', {'model': self.embed_model, 'input': texts,
                                       'truncate': True, 'keep_alive': '5m'}, timeout=120)
        values = np.asarray(data.get('embeddings', []), dtype=float)
        if values.ndim != 2 or len(values) != len(texts) or not np.isfinite(values).all():
            raise LLMUnavailable('Embedding có kích thước hoặc giá trị không hợp lệ.')
        norms = np.linalg.norm(values, axis=1, keepdims=True)
        if np.any(norms == 0):
            raise LLMUnavailable('Embedding rỗng.')
        return values / norms
