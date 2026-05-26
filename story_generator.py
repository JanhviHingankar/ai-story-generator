import os
os.environ["USE_TF"] = "NO"
os.environ["USE_TORCH"] = "YES"

from transformers import pipeline, set_seed

def generate_story(generator, title, prompt, max_length=100, temperature=0.7):
    print(f"\nGenerating {title}...")
    
    # Expected Skills used: max_length, num_return_sequences, temperature
    outputs = generator(
        prompt,
        max_length=max_length,
        num_return_sequences=1,
        temperature=temperature,
        truncation=True,
        pad_token_id=50256  # suppressing the pad_token_id warning for GPT2
    )
    
    print(f"\n--- {title.upper()} ---")
    print(outputs[0]['generated_text'])
    print("=" * 50)

def main():
    # Required Task: Load text-generation pipeline and Use model: gpt2
    print("Loading text-generation pipeline with gpt2 model...")
    generator = pipeline('text-generation', model='gpt2', framework='pt')
    
    # Setting a seed for reproducible results
    set_seed(42)

    # 1. Space Story
    # Utilizing the Example Prompt from the requirements
    space_prompt = "In the year 2050, robots started to colonize the asteroid belt, when suddenly they discovered"
    generate_story(generator, "Space Story", space_prompt, max_length=150, temperature=0.85)

    # 2. Horror Story
    horror_prompt = "The cabin in the woods had been abandoned for decades, but tonight, the lights flickered on and"
    generate_story(generator, "Horror Story", horror_prompt, max_length=150, temperature=0.9)

    # 3. Motivational Paragraph
    motivational_prompt = "Even when the odds are stacked against you and the journey feels impossible, you must realize that"
    generate_story(generator, "Motivational Paragraph", motivational_prompt, max_length=100, temperature=0.7)

if __name__ == "__main__":
    main()
