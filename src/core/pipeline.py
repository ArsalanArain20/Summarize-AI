import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from src.models.model import Models_Class
from langchain_core.prompts import load_prompt
from src.utils.schemas import AdditionalData
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain.schema.runnable import RunnableSequence, RunnableParallel, RunnablePassthrough
 


def Backend(user_input):
    # Load Prompt
    prompt = load_prompt(os.path.join('src/models', 'summarize_prompt.json'))
    feature_prompt = load_prompt(os.path.join('src/models', 'features_prompt.json'))

    # partial parser
    partial_parser= PydanticOutputParser(pydantic_object=AdditionalData)
    prompt_with_partial = feature_prompt.partial(format_instructions=partial_parser.get_format_instructions())

    # Other Parser
    parser = StrOutputParser()

    # Model class 
    model_class = Models_Class()
    model1 = model_class.get_summarize_model()  # This is now a runnable
    model2 = model_class.get_features_model()  # This is now a runnable


    # First Chain
    chain1 =  RunnableSequence(prompt, model1, parser)

    # Second Chain
    chain2 = RunnableParallel(
        {
            'Summary': RunnablePassthrough(),
            'Features': RunnableSequence(prompt_with_partial, model2, parser)     
        }
    )

    # Chain Invocation
    Final_Chain = RunnableSequence(chain1, chain2)

    result = Final_Chain.invoke({'input': user_input})

    return result.get('Summary'), result.get('Features')