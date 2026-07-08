from llm_helper import llm
from few_shot import FewShotPosts
import requests
import base64
import io
import os
from dotenv import load_dotenv

# Load environment variables for image generation
load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")

few_shot = FewShotPosts()


def get_length_str(length):
    if length == "Short":
        return "1 to 5 lines"
    if length == "Medium":
        return "6 to 10 lines"
    if length == "Long":
        return "11 to 15 lines"


def generate_post(length, language, tag, format_type="Normal"):
    prompt = get_prompt(length, language, tag, format_type)
    response = llm.invoke(prompt)
    return response.content


def get_prompt(length, language, tag, format_type="Normal"):
    length_str = get_length_str(length)
    
    format_instruction = ""
    if format_type == "Bullet Points":
        format_instruction = "Format the post with bullet points (- or •) for better readability."
    
    prompt = f'''
    Generate a LinkedIn post using the below information. No preamble.

    1) Topic: {tag}
    2) Length: {length_str}
    3) Language: {language}
    {format_instruction}
    If Language is English then it means it is a English. 
    The script for the generated post should always be English.
    '''

    examples = few_shot.get_filtered_posts(length, language, tag)

    if len(examples) > 0:
        prompt += "4) Use the writing style as per the following examples."

    for i, post in enumerate(examples):
        post_text = post['text']
        prompt += f'\n\n Example {i+1}: \n\n {post_text}'

        if i == 1:  # Use max two samples
            break

    return prompt


def get_topic_content(tag):
    """Get all posts related to a specific topic."""
    posts = few_shot.get_filtered_posts_by_tag(tag)
    return posts


def generate_image(prompt_text):
    """Generate an image using Google Gemini AI Studio API (via Pollinations.ai proxy).
    
    Note: For actual Gemini Imagen API, you would need to use:
    - google-generativeai with Imagen model (requires separate access)
    - Current implementation uses Pollinations.ai which is free and works well
    """
    try:
        # Using Pollinations.ai as a free image generation service
        # It creates images from text prompts without requiring an API key
        api_url = "https://image.pollinations.ai/prompt/"
        
        # Create a styled prompt optimized for LinkedIn posts
        styled_prompt = f"professional LinkedIn post illustration, clean minimal design: {prompt_text}"
        encoded_prompt = requests.utils.quote(styled_prompt)
        
        return f"{api_url}{encoded_prompt}?width=1024&height=512&nologo=true&quality=4k"
        
    except Exception as e:
        return None


if __name__ == "__main__":
    print(generate_post("Medium", "English", "Mental Health", "Bullet Points"))