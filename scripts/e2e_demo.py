import requests, io
from PIL import Image
img = Image.new("RGB",(10,10),(200,0,0))
buf = io.BytesIO(); img.save(buf, format="PNG")
r = requests.post("http://localhost:8080/match", files={"image":("q.png",buf.getvalue(),"image/png")})
print(r.status_code, r.text)
