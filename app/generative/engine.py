# === Generative AI Engine ===
# Uncomment and configure the providers you need.
# This module wraps LLM providers (Vertex AI, Azure OpenAI, AWS Bedrock, etc.)
# into a unified interface for use with LangChain.

# from langchain_google_vertexai import (
#     VertexAI,
#     ChatVertexAI,
#     HarmBlockThreshold,
#     HarmCategory,
# )
# from config.setting import env
# from config.credentials import google_credential

# class GenAI:
#     def __init__(self):
#         self.project = env.GOOGLE_PROJECT_NAME        
#         self.credentials = google_credential()
    
#     def chatGgenai(
#         self,
#         model: str,
#         temperature=0.0,
#         safety_settings={
#             HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
#             HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
#         },
#         **kwargs
#     ):
#         return ChatVertexAI(
#             model_name=model,
#             temperature=temperature,
#             safety_settings=safety_settings,
#             project=self.project,
#             max_retries=1,
#             credentials=self.credentials,
#             **kwargs
#         )