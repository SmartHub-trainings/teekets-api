from fastapi import APIRouter
from src.schemae.ai_assistant_schema import AiEventGenerator
from dotenv import load_dotenv
import os
from groq import Groq
import json

load_dotenv()

ai_router = APIRouter(tags=["AI Assistant"])

GROQ_API_KEY=os.getenv("GROQ_API_KEY")
print(GROQ_API_KEY)

client = Groq(api_key=GROQ_API_KEY)

# i need  model for image generation
# model="black-forest-labs/FLUX.1-schnell-Free"
# give an alternative model if this one is not available




def generate_title_and_description(content: str):
    """
    Generate a title and description for an event based on the user's input.
    
    Args:
        content (str): The user's input about the event.
        
    Returns:
        dict: A dictionary containing the generated title and description.
    """

    user_prompt = f"""You're a helpful assistant that generates event content and you're very good at generating meaningful title and detailed 
                description from user input about an event. Based on the following user description '{content}'
                 generate title and description that is engaging.
                 Your response should be in a json format {{title: string, description: string}}"""
   
    response = client.chat.completions.create(
        model="moonshotai/kimi-k2-instruct-0905",
        messages=[
            {"role": "user", "content": user_prompt}
        ]
    )
    
    return json.loads(response.choices[0].message.content)

def generate_image(content: str):
    """
    Generate an image for an event based on the user's input.
    
    Args:
        content (str): The user's input about the event.
        
    Returns:
        dict: A dictionary containing the generated image uri/url.
    """

    user_prompt = f"""You're a helpful assistant that generatesevent images. Based on the following user description '{content}'
                 generate an image that is engaging and return the imag uri/url.
                 Your response should be in uri/url as a string."""
   
    response = client.chat.completions.create(
        model="black-forest-labs/FLUX.1-schnell-Free",
        messages=[
            {"role": "user", "content": user_prompt}
        ]
    )
    print(response.choices[0].message.content)
    
    return response.choices[0].message.content


@ai_router.post("/event-content-generator")
def ask_handler(payload:AiEventGenerator):
   out_response =generate_title_and_description(payload.content)
   out_image = generate_image(payload.content)
   
   return {
       "message": "Event content generator endpoint",
       "data":{"request":payload.content,"response":{**out_response, "image": out_image}},
       "status_code":200,
       "success":True
   }
