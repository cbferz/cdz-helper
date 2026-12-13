from pathlib import Path

def read_images(paths):
    try:
        from PIL import Image, ImageOps, ImageEnhance
        import pytesseract
    except Exception as e:
        raise RuntimeError("Для OCR установите Pillow, pytesseract и Tesseract OCR (языки rus+eng).") from e
    parts=[]
    for path in paths:
        try:
            im=Image.open(path).convert("RGB")
            im=ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(1.7)
            txt=pytesseract.image_to_string(im, lang="rus+eng").strip()
            parts.append(f"[{Path(path).name}]\\n{txt}")
        except Exception as e:
            parts.append(f"[{Path(path).name}] Ошибка OCR: {e}")
    return "\\n\\n".join(parts)
