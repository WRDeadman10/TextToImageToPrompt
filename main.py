import sys
import argparse
from visual_prompt_generator import VisualPromptGenerator

def main():
    parser = argparse.ArgumentParser(description="AI Visual Prompt Generator Pipeline")
    parser.add_argument("description", type=str, nargs="?", help="The text description to visualize")
    args = parser.parse_args()

    description = args.description
    if not description:
        description = input("Enter a visual description: ").strip()

    if not description:
        print("Error: No description provided.")
        sys.exit(1)

    try:
        pipeline = VisualPromptGenerator()
        results = pipeline.run(description)
        
        print("\n" + "="*50)
        print("PIPELINE COMPLETE")
        print("="*50)
        print(f"\nTOP 3 REFERENCE IMAGES:")
        for i, img in enumerate(results["top_images"], 1):
            print(f"{i}. ID: {img['id']} | URL: {img['full_url']}")
            
        print(f"\nOPTIMIZED PROMPT:")
        print("-" * 20)
        print(results["final_prompt"])
        print("-" * 20)
        
    except Exception as e:
        print(f"\n[!] Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
