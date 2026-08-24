import os

from dotenv import load_dotenv

# load the environment from .env

load_dotenv()

class Settings:
        #############################
        #####  LLM  ############
        #############################

        GROQ_API_KEY=os.getenv("GROQ_API_KEY")

        ############################################
        ######## PINECONE #########
        ##############################

        PINECONE_API_KEY=os.getenv("PINECONE_API_KEY")
        PINECONE_INDEX_NAME=os.getenv("PINECONE_INDEX_NAME")

        ### GROQ MODEL ######

        GROQ_MODEL="openai/gpt-oss-120b"

        # EMBEDDING MODEL ##

        EMBEDDING_MODEL="sentence-transformer/all-MiniLM-L6-v2"