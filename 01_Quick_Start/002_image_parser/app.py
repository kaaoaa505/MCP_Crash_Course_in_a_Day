import os
import sys
import base64
from openai import OpenAI  # Ensure you have run: pip install openai

# Configuration dictionary
config = {
    "base_url": "http://localhost:11434/v1",
    "api_key": "something-doesnt-matter"
}

# --- PATH FIX: This ensures the script looks in its own folder ---
base_path = os.path.dirname(os.path.abspath(__file__))
image_folder = os.path.join(base_path, "images")

# Check if the image directory exists
if not os.path.isdir(image_folder):
    print(f"Error: Folder '{image_folder}' not found.")
    sys.exit()

# Initialize the API Client
client = OpenAI(
    api_key=config["api_key"],
    base_url=config["base_url"]
)

# Find .jpg and .png files
image_files = [f for f in os.listdir(image_folder)
                if os.path.isfile(os.path.join(image_folder, f)) and
                (f.lower().endswith(".jpg") or f.lower().endswith(".png"))]

# Check if any images were found
if not image_files:
    print(f"No .jpg or .png files found in '{image_folder}'.")
    sys.exit()

# Loop through and process images
for image_file in image_files:
    image_path = os.path.join(image_folder, image_file)
    print(f"Processing image: {image_path}")

    # Logic to get image type and base64 string
    image_extension = image_file.split('.')[-1].lower()
    image_type = "jpeg" if image_extension == "jpg" else "png"

    with open(image_path, "rb") as image_file:
        base64_image = base64.b64encode(image_file.read()).decode('utf-8')

    data_url = f"data:image/{image_type};base64,{base64_image}"

    try:
        response = client.chat.completions.create(
            # model="gemma-3-12b-it-qat",
            model="qwen3-vl:2b",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Describe this image in detail.",
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": data_url},
                        },
                    ],
                }
            ],
        )
        print(f"Response for {image_file}:")
        print(response.choices[0].message.content)
        
    except Exception as e:
        print(f"Error calling API for image {image_path}: {e}")
