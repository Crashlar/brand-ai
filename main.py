from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
from pydantic import BaseModel, Field
import json

load_dotenv()

# Just one function that does everything
def generate_brand_name(business_description: str, model_name: str = "deepseek-ai/DeepSeek-V3.2",prompt :str = None)->str:
    """
    Generate a brand name from business description
    
    Args:
        business_description: Text about the business
        model_name: Which AI model to use
        prompt: Custom instructions (optional)
    
    Returns:
        Generated name as string
    """
    
    # Default prompt if none provided
    if prompt is None:
        prompt = "Create a catchy, brandable name for this company: {text}"
    
    # Simple output class
    class SimpleName(BaseModel):
        name: str = Field(description="Company name")
    
    # Setup everything
    llm = ChatHuggingFace(llm=HuggingFaceEndpoint(model=model_name, task="text_generation"))
    parser = PydanticOutputParser(pydantic_object=SimpleName)
    
    prompt_template = PromptTemplate(
        template=f"{prompt}\n\n{{format_instructions}}",
        input_variables=['text'],
        partial_variables={"format_instructions": parser.get_format_instructions()}
    )
    
    # Run it
    chain = prompt_template | llm | parser
    result = chain.invoke({"text": business_description})
    
    return result.name






if __name__ == "__main__":
    
    business_description = """
    Premium beverage company making craft beers and spirits.
    Focus on sustainability and traditional brewing methods.
    """
    
    
    
    name = generate_brand_name(business_description)
    print(f"Generated name: {name}")
    
    # With custom prompt
    name = generate_brand_name(
        business_description,
        prompt="Make a modern, tech-sounding name for: {text}"
    )
    print(f"Tech-style name: {name}")
    
    # Try different model
    name = generate_brand_name(
        business_description,
        model_name="mistralai/Mistral-7B-Instruct-v0.2"
    )
    print(f"Using Mistral: {name}")