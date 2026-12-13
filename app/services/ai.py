async def ask_ai(prompt: str) -> str:
    try:
        from g4f.client import AsyncClient
        client = AsyncClient()
        result = await client.chat.completions.create(
            model="auto",
            messages=[
                {"role":"system","content":"Ты точный учебный помощник. Отвечай по-русски, не выдумывай факты и источники."},
                {"role":"user","content":prompt}
            ])
        text = result.choices[0].message.content
        if not text:
            raise RuntimeError("AI вернул пустой ответ")
        return str(text).strip()
    except Exception as e:
        raise RuntimeError(f"g4f не смог получить ответ: {type(e).__name__}: {e}") from e
