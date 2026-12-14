import requests

resposta = requests.get("https://api.github.com/users/octocat", timeout=30)
print(resposta.status_code)
dados = resposta.json()
print(dados["name"])
print(dados["public_repos"])