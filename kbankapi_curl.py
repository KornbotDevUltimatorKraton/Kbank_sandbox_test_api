import requests

url = "https://openapi-sandbox.kasikornbank.com/v2/oauth/token"

headers = {
    "Authorization": "Basic OTR1YmlHWTRITlJ0cUhvd3lRa1JBVHc5SzZoSWtnWmg6YmhzemtsZXhYR3VneExqSA==",
    "Content-Type": "application/x-www-form-urlencoded",
    "env-id": "OAUTH2",
    "x-test-mode": "true"
}

data = {
    "grant_type": "client_credentials"
}

response = requests.post(url, headers=headers, data=data)

print(response.status_code)
print(response.text)
