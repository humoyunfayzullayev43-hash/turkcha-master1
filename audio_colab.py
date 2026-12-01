# Google Colab uchun: turkcha so‘zlarni MP3 qilib, audio.zip ga joylaydi.
# 1) Colab’da shu faylni ishga tushiring (yoki kodni katakka nusxalang).
# 2) Oldin shared.json faylini Colab’ga yuklang (chapdagi papka belgisi orqali).

import json, os, zipfile, asyncio
# Oldin Colab katagiga yozing: !pip install -q edge-tts

import edge_tts
from google.colab import files

VOICE = "tr-TR-EmelNeural"   # turkcha ayol ovozi; erkak uchun "tr-TR-AhmetNeural"
OUT = "audio"
os.makedirs(OUT, exist_ok=True)

data = json.load(open("shared.json", encoding="utf-8"))
words = set()
for lv in data["levels"]:
    for u in lv["units"]:
        for w in u["words"]:
            words.add(w["tr"].strip())

async def make(text):
    name = text.encode("utf-8").hex() + ".mp3"
    path = os.path.join(OUT, name)
    if os.path.exists(path):
        return
    await edge_tts.Communicate(text, VOICE).save(path)

async def main():
    for i, w in enumerate(sorted(words), 1):
        try:
            await make(w)
        except Exception as e:
            print("XATO:", w, e)
        if i % 200 == 0:
            print(i, "/", len(words))

asyncio.run(main())

with zipfile.ZipFile("audio.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in os.listdir(OUT):
        z.write(os.path.join(OUT, f), os.path.join("audio", f))
print("Tayyor:", len(words), "ta so‘z")
files.download("audio.zip")
