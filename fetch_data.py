import os
import requests

os.makedirs("data/tuberculosis_cxr", exist_ok=True)
api_url = "https://nih.gov"

response = requests.get(api_url).json()

for item in response.get("list", []):
    img_path = item.get("imgLarge") or item.get("imgThumb")
    if img_path:
        img_url = f"https://openi.nlm.nih.gov{img_path}"
        filename = os.path.basename(img_path)
        img_data = requests.get(img_url).content
        with open(f"data/tuberculosis_cxr/{filename}", "wb") as f:
            f.write(img_data)
