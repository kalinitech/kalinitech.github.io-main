import requests
import zipfile
import os

# Image URLs for latest MacBook models
image_urls = {
    "MacBook_Air_13_M4.jpg": "https://images.openai.com/thumbnails/url/6SNSwXicu1mUUVJSUGylr5-al1xUWVCSmqJbkpRnoJdeXJJYkpmsl5yfq5-Zm5ieWmxfaAuUsXL0S7F0Tw5MrjQwd88Oz88vdzH3ybAws3TX9TJMCsxyzAzXNcupKKus8Mh0SSooDTNxK3HM1rWw8Kvwck8OKnFTKwYAsWwooQ",
    "MacBook_Air_15_M4.jpg": "https://images.openai.com/thumbnails/url/5pQjfHicu1mSUVJSUGylr5-al1xUWVCSmqJbkpRnoJdeXJJYkpmsl5yfq5-Zm5ieWmxfaAuUsXL0S7F0Tw4pDw7MCrZMc82K9w_PdykJTssx9csNcK0sr4wMyQ2pMjEsTqooS_IvS3f19HGvLPHIyc6KSgvUTXSpClQrBgBEfyst",
    "MacBook_Pro_14_M4.jpg": "https://images.openai.com/thumbnails/url/ccoFQXicu1mSUVJSUGylr5-al1xUWVCSmqJbkpRnoJdeXJJYkpmsl5yfq5-Zm5ieWmxfaAuUsXL0S7F0Tw7JsfTwcTaOD6owTU928y83cC7PyTQpqSxPrUoMD_QIrMgLNC8KS_dKDXeyjPdM8csMD4sqdvV1KYk0c1QrBgAjXSoV",
    "MacBook_Pro_16_M4.jpg": "https://images.openai.com/thumbnails/url/QDdyT3icu1mUUVJSUGylr5-al1xUWVCSmqJbkpRnoJdeXJJYkpmsl5yfq5-Zm5ieWmxfaAuUsXL0S7F0Tw4OqMgyNwwzL7D0ys7XTSx3zwxyTokM98x1LggssEzS9S6wLA1OcrNwDjFNLjKriHf0TtENDHUuN3dVKwYAtjwoaQ",
}

# Create a folder to store images
folder = "macbook_images"
os.makedirs(folder, exist_ok=True)

# Download each image
for name, url in image_urls.items():
    print(f"Downloading {name}...")
    response = requests.get(url)
    if response.status_code == 200:
        with open(os.path.join(folder, name), "wb") as f:
            f.write(response.content)
    else:
        print(f"Failed to download {name}")

# Create a ZIP file
zip_filename = "macbook_hd_images.zip"
with zipfile.ZipFile(zip_filename, "w") as zipf:
    for name in image_urls.keys():
        zipf.write(os.path.join(folder, name), name)

print(f"\n✅ All images saved and zipped into {zip_filename}")
