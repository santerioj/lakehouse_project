import requests

def send_slack_alert(message: str):
    webhook_url = "https://hooks.slack.com/services/SEU_WEBHOOK"
    payload = {"text": message}
    requests.post(webhook_url, json=payload)
