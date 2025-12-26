import os
import pandas as pd
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
from few_shots import few_shots

def run_sql_question(question: str):
    api_key = os.getenv("GOOGLE_API_KEY")
    db_url = os.getenv("DATABASE_URL")

    db = SQLDatabase.from_uri(db_url)
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        google_api_key=api_key,
        temperature=0
    )

    example_prompt = PromptTemplate(
        input_variables=["Question", "SQLQuery", "Answer"],
        template="\nQuestion: {Question}\nSQLQuery: {SQLQuery}\nAnswer: {Answer}"
    )

    prompt_template = FewShotPromptTemplate(
        examples=few_shots,
        example_prompt=example_prompt,
        prefix="""You are a PostgreSQL expert. Given an input question, create a syntactically correct PostgreSQL query.
        Rules:
        - Output ONLY the SQL query. 
        - IMPORTANT: Always use descriptive aliases for aggregated columns (e.g., SUM(stock_quantity) AS "Total Stock", SUM(price) AS "Total Value"). 
        - Use table t_shirts (and discounts if needed).
        - Use LOWER(column) for text comparisons.
        - Start directly with SELECT. No markdown.""",
        suffix="\nQuestion: {question}\nTable Info: {table_info}\nSQLQuery: ",
        input_variables=["question", "table_info"]
    )

    try:
        table_info = db.get_table_info()
        full_prompt = prompt_template.format(question=question, table_info=table_info)
        sql_response = llm.invoke(full_prompt).content
        sql = sql_response.replace("```sql", "").replace("```", "").strip()

        df = pd.read_sql(sql, db._engine)

        if df.empty:
            return sql, df, "I found the matching category, but it looks like we are currently out of stock for those specific items."

        answer_prompt = (
            f"User asked: {question}. \n"
            f"Data results: {df.to_string()}. \n"
            "Summarize the data for the user. If the data shows 'None' or is empty, explain that we don't have that in stock."
        )
        answer = llm.invoke(answer_prompt).content.strip()
        return sql, df, answer

    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg:
            return None, None, "QUOTA_ERROR"
        return None, None, f"Database Error: {error_msg}"