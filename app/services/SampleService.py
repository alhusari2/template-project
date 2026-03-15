class SampleService:
    """
    Sample service layer. Business logic goes here.
    Controllers should delegate to services for any non-trivial operations.
    """
    
    @staticmethod
    async def get_sample_data():
        return {"message": "Hello from SampleService"}