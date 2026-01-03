from langchain_ollama import ChatOllama
import json

llm = ChatOllama(model="llama3.2:3b", temperature=0.6)

def generate_restaurant_name_and_items(cuisine):
    response = llm.invoke( f"""
        Give me 1 fancy {cuisine} restaurant name and return as restaurant_name.
        Give a menu with just names as a comma separated list related to the {cuisine}
        Return ONLY valid JSON. No explanation.

        Schema:
        {{
            "restaurant_name": string,
            "menu_items": [string, string]
        }} 

    """)

    return json.loads(response.content)