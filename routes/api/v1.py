import app.schemas as schemas
from fastapi import APIRouter
from app.controllers.SampleController import sampleController

router = APIRouter()


@router.get("/test")
async def endpoint_test():
    return sampleController.process_input(schemas.SimulateItem(text="Hello"))