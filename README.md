# AI Story Generator

This project generates short stories using Hugging Face's `transformers` library with the `gpt2` model.

## Features
Generates text across three different genres based on starting prompts:
- **Space Story:** Utilizes an example prompt starting with "In the year 2050, robots started..."
- **Horror Story:** A custom spine-chilling prompt.
- **Motivational Paragraph:** A custom motivational prompt.

## Setup Instructions
1. Clone this repository or copy the code files.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Python generator script:
   ```bash
   python story_generator.py
   ```

## Technical Implementations & Skills Demonstrated
- Loaded the Hugging Face `text-generation` pipeline.
- Defined model as `gpt2`.
- Used parameters to fine-tune text generation:
  - `max_length`: Configured the maximum number of tokens to generate to prevent excessively long or cut-off outputs.
  - `num_return_sequences`: Specifically returned a single, clean generated sequence for each prompt.
  - `temperature`: Adjusted the creativity of the text. E.g., increased temperature for the Horror and Space stories (0.85-0.9) for higher creativity, and lowered it for the Motivational paragraph (0.7) to keep the text more focused and deterministic.

## Submission Details
- **GitHub Link:** [Please insert your GitHub repository URL here]
- **Deployment Link:** [Please insert your Deployment/Spaces URL here, if applicable]
