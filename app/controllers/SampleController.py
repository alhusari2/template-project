from app.utils.HttpResponseUtils import response_success, response_error
from app import schemas

class SampleController:
    def __init__(self):
        pass
    
    def process_input(self, input: schemas.SimulateItem):
        return response_success(data=input)


sampleController = SampleController()