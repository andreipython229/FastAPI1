from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from typing import Optional

app = FastAPI(title="Tunejdec - Обмен валют")

templates = Jinja2Templates(directory="templates")

# Курсы валют (можно заменить на API в будущем)
EXCHANGE_RATES = {
    "USD": {"buy": 2.9800, "sell": 2.9420, "name": "Доллар США"},
    "EUR": {"buy": 3.4450, "sell": 3.4150, "name": "Евро"},
    "RUB": {"buy": 3.7000, "sell": 3.6560, "name": "Российский рубль (100)"},
    "BYN": {"buy": 1.0, "sell": 1.0, "name": "Белорусский рубль"},
}

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """Главная страница с курсами валют"""
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "rates": EXCHANGE_RATES}
    )

@app.get("/converter", response_class=HTMLResponse)
def converter_page(request: Request):
    """Страница конвертера валют"""
    return templates.TemplateResponse(
        "converter.html",
        {"request": request, "rates": EXCHANGE_RATES}
    )

@app.post("/convert")
def convert_currency(
    request: Request,
    amount: float = Form(...),
    from_currency: str = Form(...),
    to_currency: str = Form(...)
):
    """Конвертация валют"""
    if from_currency not in EXCHANGE_RATES or to_currency not in EXCHANGE_RATES:
        return templates.TemplateResponse(
            "converter.html",
            {
                "request": request,
                "rates": EXCHANGE_RATES,
                "error": "Неверная валюта"
            }
        )
    
    # Конвертация валют
    # Если конвертируем в/из BYN - используем прямую конвертацию
    if from_currency == "BYN":
        # Из BYN в другую валюту: делим на курс покупки
        if to_currency == "BYN":
            result = amount
        else:
            result = amount / EXCHANGE_RATES[to_currency]["buy"]
    elif to_currency == "BYN":
        # В BYN из другой валюты: умножаем на курс покупки
        result = amount * EXCHANGE_RATES[from_currency]["buy"]
    else:
        # Конвертация между валютами через BYN
        # Сначала конвертируем в BYN
        byn_amount = amount * EXCHANGE_RATES[from_currency]["buy"]
        # Потом конвертируем из BYN в целевую валюту
        result = byn_amount / EXCHANGE_RATES[to_currency]["buy"]
    
    return templates.TemplateResponse(
        "converter.html",
        {
            "request": request,
            "rates": EXCHANGE_RATES,
            "result": round(result, 4),
            "amount": amount,
            "from_currency": from_currency,
            "to_currency": to_currency
        }
    )

@app.get("/api/rates")
def get_rates():
    """API для получения курсов валют"""
    return {"rates": EXCHANGE_RATES}

@app.get("/health")
def health():
    """Проверка здоровья сервиса"""
    return {"status": "ok", "service": "Tunejdec"}

