dados = {
    "version": 0.6,
    "elements": [
        {
            "type": "node",
            "id": 123,
            "lat": 40.64,
            "lon": -8.65,
            "tags": {"name": "Salão Ana", "shop": "hairdresser", "phone": "+351 234 000 000"}
        },
        {
            "type": "node",
            "id": 456,
            "lat": 40.63,
            "lon": -8.64,
            "tags": {"name": "Barbearia Zé", "shop": "hairdresser"}
        },
        {
            "type": "node",
            "id": 789,
            "lat": 40.62,
            "lon": -8.66,
            "tags": {"shop": "hairdresser"}
        }
    ]
}


print(len(dados["elements"]))

print(dados["elements"][0]["tags"]["phone"])

for c in dados["elements"]:
    print(c["tags"].get("name", "sem nome"))

for a in dados["elements"]:
    if "phone" in a["tags"]:
        print(a["tags"].get("name", "sem nome") , "->" , a["tags"].get("phone", ""))

resultados = list()


for h in dados["elements"]:
    if "website" not in h["tags"]:
        mini_dict = {"nome" : h["tags"].get("name", "sem nome"), "telefone" : h["tags"].get("phone","")}
        resultados.append(mini_dict)

print(resultados)