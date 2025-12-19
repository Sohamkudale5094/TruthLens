import os
from dotenv import load_dotenv

load_dotenv()


ALGORITHM=os.getenv("ALGORITHM")
DB_NAME=os.getenv("DB_NAME")
DB_PORT=os.getenv("DB_PORT")
DB_HOST=os.getenv("DB_HOST")
DB_PASS=os.getenv("DB_PASS")
DB_USER=os.getenv("DB_USER")
SECRET_KEY=os.getenv("SECRET_KEY")



CHUNKING_SIZE=int(os.getenv("CHUNKING_SIZE"))
CHUNKING_OVERLAP=int(os.getenv("CHUNKING_OVERLAP"))

EMBEDDING_MODEL=os.getenv("EMBEDDING_MODEL")

LLM_API_KEY=os.getenv("LLM_API_KEY")

OUTPUT_PARSER_MODEL=os.getenv("OUTPUT_PARSER_MODEL")



