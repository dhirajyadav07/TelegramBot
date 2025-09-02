from rembg import remove
from PIL import Image
import io

def remove_bg(image_bytes: bytes) -> bytes:
    input_image = Image.open(io.BytesIO(image_bytes))
    output = remove(input_image)
    img_byte_arr = io.BytesIO()
    output.save(img_byte_arr, format="PNG")
    return img_byte_arr.getvalue()
