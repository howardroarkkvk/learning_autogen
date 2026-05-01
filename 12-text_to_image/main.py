import os
from huggingface_hub import InferenceClient
import dotenv

dotenv.load_dotenv(override=True)

print(os.getenv("HF_API_KEY"))

client = InferenceClient(
    provider="nscale",
    api_key=os.getenv("HF_API_KEY"),
)

# output is a PIL.Image object
image = client.text_to_image(
    "Astronaut riding a horse",
    model="stabilityai/stable-diffusion-xl-base-1.0",
)
# print(image)
# # You can access the image with PIL.Image for example
# import io
# from PIL import Image

# image = Image.open(io.BytesIO(image_bytes))
image.save("test.png")