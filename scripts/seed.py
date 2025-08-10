import os, json
os.makedirs("data/sample_catalog", exist_ok=True)
items=[
  {"product_id":"1","name":"Red Shoe","category":"shoes","price":49.0,"image_path":"shoe1.png","text":"red running shoe"},
  {"product_id":"2","name":"Blue Shoe","category":"shoes","price":59.0,"image_path":"shoe2.png","text":"blue running shoe"}
]
with open("data/sample_catalog/products.json","w") as f: json.dump(items,f,indent=2)
open("data/sample_catalog/shoe1.png","wb").write(b"fakeimg1")
open("data/sample_catalog/shoe2.png","wb").write(b"fakeimg2")
