from fastapi import FastAPI
from app.api.phone.routes import router as phone_router
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware


# Глобальный лимитер: 3 запроса в секунду на IP
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["1/second"]
)

app = FastAPI(
    title="FastAPI Redis Example",
    description="Сервис для работы с адресами клиентов по телефону",
    version="1.0.0",
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)
app.include_router(phone_router)

@app.on_event("startup")
async def startup_event():
    print("Приложение запущено, Redis готов к работе")

@app.on_event("shutdown")
async def shutdown_event():
    print("Приложение завершает работу")