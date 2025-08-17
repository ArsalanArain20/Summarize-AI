# Imports
from langchain_core.prompts import PromptTemplate

# Write Prompt 1
summarize_prompt = PromptTemplate(
     template="""
    # Role: You are a world class text summarizer over 15 years of experience with carefully the text
    into concise summary with accurately capture its tone and main ideas.
    # Goal:Your Goal is to Summarize the user context in a clear and concise manner.
    # Context: This Task is to summarize the user query.
    # Instruction:
    Please summarize the following text:
    1) within the limit of 250 tokens
    2) summarize in the same language as the original text
    3) highlight the key points
    ## Output specifications:
    The Output should be in a single paragraph.
    # Notes:
    1) The summary should be concise and to the point.
    2) Avoid adding any personal opinions or interpretations.
    3) Ensure that the summary accurately reflects the original text.
    4) written within the limit of 250 tokens.

    # User Query:
    Here is the User Query:{input}
    """,
    input_variables=["input"],
    validate_template=True )

# Save the prompt template
summarize_prompt.save("src/models/summarize_prompt.json")


# Features Prompt
Features_Prompt = PromptTemplate(
    template="""
You are an expert text analyzer.
Given the following input text, extract features and return **only** a valid JSON object that strictly matches the schema below.
Do NOT include any explanations, comments, or markdown code fences (```).
Do NOT add any text outside the JSON.

JSON Schema:
{format_instructions}

Input text:
{input}
""",
    input_variables=['input', 'format_instructions'],
    validate_template=True,
)


# Save the Prompt
Features_Prompt.save("src/models/features_prompt.json")

