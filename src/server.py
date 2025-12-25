from fastapi import BackgroundTasks, FastAPI
from contextlib import asynccontextmanager
from src.scheduler import Scheduler
from src.models import Request
import asyncio

# used to share the scheduler
shared_resources = {}

# we use this so we can have the scheduler startup & run before the app runs.
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("App starting up")

    scheduler = Scheduler()
    shared_resources["scheduler"] = scheduler
    scheduler_task = asyncio.create_task(scheduler.run())

    yield # app runs here

    print("App shutting down")
    scheduler_task.cancel() # to close the infinite loop in run()

app = FastAPI(lifespan=lifespan)

request_id = 0

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

@app.post("/generate")
def generate(request: Request):
    request_id += 1
    scheduler.add_request(request, request_id)

    # TODO: implement fetching the result of the request.
    response = ""
    
    return {
        "request_id": request_id,
        "message": response
    }