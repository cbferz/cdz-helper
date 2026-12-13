from .ai import ask_ai
from .search import search_sources
from .ocr import read_images

async def solve(question, images, progress):
    if images:
        progress("Распознаю фотографии…")
        extracted = read_images(images)
        question = (question + "\\n\\nРаспознанный текст:\\n" + extracted).strip()
    if not question.strip():
        raise ValueError("Введите задание или добавьте фотографию.")
    progress("Ищу независимые источники…")
    import asyncio
    sources = await asyncio.to_thread(search_sources, question)
    evidence = "\\n\\n".join(
        f"[Источник {i+1}] {s['title']}\\n{s['url']}\\n{s['text'][:3000]}"
        for i,s in enumerate(sources)
    ) or "Источники не найдены. Не выдумывай ссылки и явно укажи отсутствие подтверждений."
    progress("Готовлю объяснение…")
    answer = await ask_ai(f"""Реши учебное задание, объясни ход решения и дай итог.
Задание: {question}
Материалы веб-поиска:
{evidence}
Указывай номера источников, отделяй подтверждённое от предположений, не выдумывай факты.""")
    progress("Проверяю ответ отдельным проходом…")
    verification = await ask_ai(f"""Проверь ответ на фактические, логические и вычислительные ошибки.
Задание: {question}
Ответ: {answer}
Источники: {evidence}
Перечисли подтверждённые положения, сомнительные места и вердикт: подтверждено / частично подтверждено / недостаточно данных.""")
    return answer, verification, sources
