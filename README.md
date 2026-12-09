# Text to Image to Prompt

A small Python CLI that turns a short text description into an optimized image-generation prompt, using real reference photos as guidance.

## Pipeline

1. **Source:** search Unsplash for 15 candidate photos matching your description.
2. **Curate:** GPT-4o looks at the thumbnails (cheap) and picks the 3 best references for composition, mood and style.
3. **Engineer:** GPT-4o analyses the 3 chosen images at full resolution and writes a final, optimized prompt.

The output lists the 3 reference image IDs and URLs followed by the final prompt.

## Setup

Requires Python 3.10+ and API keys for OpenAI and Unsplash.

```bash
pip install openai requests python-dotenv
```

Create a `.env` file (never commit it):

```
OPENAI_API_KEY=<your key>
UNSPLASH_ACCESS_KEY=<your key>
```

## Usage

```bash
python main.py "a lighthouse on a cliff at golden hour"
# or run without arguments to be prompted
python main.py
```

## Layout

| Path | Role |
|---|---|
| `main.py` | CLI entry point |
| `visual_prompt_generator/pipeline.py` | Orchestrates the three steps |
| `visual_prompt_generator/services/unsplash_service.py` | Unsplash search |
| `visual_prompt_generator/services/openai_service.py` | Curation and prompt generation |
| `visual_prompt_generator/config.py` | Environment variables and model names |

## Notes

Each run makes paid OpenAI calls and uses Unsplash API quota. Check Unsplash's API guidelines for how you may use the images.
