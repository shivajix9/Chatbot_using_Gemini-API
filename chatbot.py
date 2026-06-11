from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

from config import GOOGLE_API_KEY
from prompts import career_prompt
from logger import logger

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.3
)

parser = StrOutputParser()

chain = career_prompt | model | parser


def get_response(question):
    try:
        logger.info(f"User Query: {question}")

        response = chain.invoke(
            {"question": question}
        )

        logger.info("Response generated successfully")

        return response

    except Exception as e:
        logger.error(str(e))

        return (
            "Sorry, the AI service is temporarily unavailable. "
            "Please try again later."
        )