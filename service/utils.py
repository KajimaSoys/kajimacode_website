import re

import requests
from django.conf import settings

# Characters with special meaning in Telegram Markdown (legacy mode)
_MARKDOWN_SPECIAL = re.compile(r'([_*`\[])')


def escape_markdown(value) -> str:
    """
    Экранирует пользовательский ввод, чтобы он не мог менять разметку
    сообщения (жирный текст, ссылки и т.п.) или ломать его отправку.
    """
    return _MARKDOWN_SPECIAL.sub(r'\\\1', str(value or ''))


def telepush_send(order_data: dict) -> None:
    """
    Отправляет сообщение с информацией о заявке в инстанс telepush (Telegram).
    :param order_data: Словарь с сериализованными данными полученными из заявки.
    :return: None.
    """
    telepush_url = settings.TELEPUSH_URL
    recipient_token = settings.RECIPIENT_TOKEN
    if not telepush_url or not recipient_token:
        return

    message = "Клиент не оставил сообщения"
    if order_data.get("message"):
        message = f"Клиент оставил сообщение: {escape_markdown(order_data.get('message'))}"

    data = {"text": f"*С сайта kajimacode.com поступила новая заявка!*\n"
                    f"Имя: {escape_markdown(order_data.get('name'))}\n"
                    f"Почта: {escape_markdown(order_data.get('mail'))}\n"
                    f"{message}"}
    url = f"{telepush_url}/api/messages/{recipient_token}"
    response = requests.post(
        url, json=data, headers={"Content-Type": "application/json"}, timeout=10
    )
    response.raise_for_status()
