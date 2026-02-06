from google import genai
from google.genai import types
import os
 
# Configura client con API Key da variabile d'ambiente
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

safety_settings = [
    types.SafetySetting(category="HARM_CATEGORY_DANGEROUS_CONTENT", threshold="BLOCK_NONE"),
    types.SafetySetting(category="HARM_CATEGORY_HATE_SPEECH", threshold="BLOCK_NONE"),
    types.SafetySetting(category="HARM_CATEGORY_HARASSMENT", threshold="BLOCK_NONE"),
    types.SafetySetting(category="HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold="BLOCK_NONE"),
]


config = types.GenerateContentConfig(
    temperature=0.1,         # 0=deterministico, 1=creativo
    max_output_tokens=1024,  # Lunghezza massima risposta
    safety_settings=safety_settings,
    system_instruction="""
    Sei un tutor di sicurezza informatica per studenti principianti.
    Spiega i concetti in modo semplice, con esempi pratici.
    Se non sai qualcosa, dillo chiaramente.
    """
)


# Loop per conversazione continua
while True:
    domanda = input("Tu: ")
    if domanda.lower() == "esci":
        print("Arrivederci!")
        break
 
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=domanda,
        config=config
    )
    print(f"AI: {response.text}\n")