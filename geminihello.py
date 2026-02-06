from google import genai
import os
 
# Configura client con API Key da variabile d'ambiente
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
 
# Genera risposta
response = client.models.generate_content(
    model="gemini-flash-latest",
    contents="Ciao! Chi sei?"
)
 
# Stampa output
print(response.text)