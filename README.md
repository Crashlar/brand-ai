# 🚀 Brand AI

Brand AI is a cutting-edge tool that harnesses the power of generative AI to create unique and memorable brand identities. This project goes beyond simple name generation, offering a sophisticated solution for businesses seeking a creative edge in the market. By leveraging state-of-the-art language models and integrating with the Hugging Face ecosystem, Brand AI provides a seamless and intuitive way to generate brand names that resonate with your target audience.

## How it works

The script uses the `langchain_huggingface` library to interact with a Hugging Face model and generate a brand name.

The main function `generate_brand_name` takes a business description and an optional prompt and returns a catchy brand name.

## Setup

1.  **Clone the repository:**
    ```bash
    https://github.com/Crashlar/brand-ai.git
    cd brand-ai
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up environment variables:**
    Create a `.env` file in the root of the project and add your Hugging Face API token:
    ```
    HUGGINGFACEHUB_API_TOKEN="your-token-here"
    ```

## Usage

You can run the script directly:

```bash
python main.py
```

This will run the example in the `if __name__ == "__main__":` block.

You can also import the `generate_brand_name` function into your own scripts:

```python
from main import generate_brand_name

business_description = "A company that sells handmade soaps."
name = generate_brand_name(business_description)
print(name)
```
