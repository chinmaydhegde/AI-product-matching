import gradio as gr
import requests
import io

API = "http://api:8080/match"

def do_match(img):
    """Send image to API and format match results"""
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    r = requests.post(API, files={"image": ("q.png", buf.getvalue(), "image/png")})
    
    if r.ok:
        data = r.json()
        best = data.get("best", {})
        return f"{best.get('product_id','?')} (score={best.get('score',0):.4f})"
    return "error"

demo = gr.Interface(
    fn=do_match,
    inputs=gr.Image(type="pil"),
    outputs="text",
    title="Sereact Product Matcher"
)

demo.launch(server_name="0.0.0.0", server_port=7860)
