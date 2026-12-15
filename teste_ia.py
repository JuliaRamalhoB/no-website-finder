from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explica numa frase o que é um cabeleireiro"
)
print(interaction.output_text)