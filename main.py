from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

with open("assets/_ (4).jpeg", "rb") as f:
    image_bytes = f.read()


def main():
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=[
            types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
            "Caption this image",
        ],
    )

    print(response.text)


if __name__ == "__main__":
    main()
