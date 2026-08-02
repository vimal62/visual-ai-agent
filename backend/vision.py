import ollama


def analyze_image(image_path, title, url):

    prompt = f"""
You are a browser activity analyzer.

Browser Title:
{title}

Browser URL:
{url}

Analyze both the screenshot and browser metadata.

Return:

Website:
Activity:
Summary:
"""

    response = ollama.chat(
        model="llava",
        messages=[
            {
                "role": "user",
                "content": prompt,
                "images": [image_path]
            }
        ]
    )

    return response["message"]["content"]