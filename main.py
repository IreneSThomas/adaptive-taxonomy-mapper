"""
Adaptive Taxonomy Mapper - Main Entry Point

Usage:
    python main.py [--model MODEL_NAME] [--fallback]

Examples:
    python main.py                          # Use default flan-t5-large model
    python main.py --model mistral-7b       # Use Mistral-7B-Instruct
    python main.py --fallback               # Use rule-based fallback (fast, no downloads)
"""

import argparse
from pathlib import Path
from src.mapper import TaxonomyMapper


def main():
    """Main entry point for the taxonomy mapper."""
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Adaptive Taxonomy Mapper - Map user content to internal taxonomy"
    )
    parser.add_argument(
        "--model",
        type=str,
        default="flan-t5-large",
        choices=["flan-t5-large", "flan-t5-xl", "mistral-7b", "gemini"],
        help="LLM model to use (default: flan-t5-large, use 'gemini' for free API)"
    )
    parser.add_argument(
        "--fallback",
        action="store_true",
        help="Use rule-based fallback instead of LLM (fast, no downloads)"
    )
    parser.add_argument(
        "--taxonomy",
        type=str,
        default="data/taxonomy.json",
        help="Path to taxonomy JSON file"
    )
    parser.add_argument(
        "--test-cases",
        type=str,
        default="data/test_cases.json",
        help="Path to test cases JSON file"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="outputs/results.json",
        help="Path to save results"
    )
    
    args = parser.parse_args()
    
    # Initialize mapper
    mapper = TaxonomyMapper(
        taxonomy_path=args.taxonomy,
        model_name=args.model,
        use_fallback=args.fallback
    )
    
    try:
        # Process test cases
        results = mapper.process_test_cases(args.test_cases)
        
        # Display results
        mapper.display_results(results)
        
        # Save results
        mapper.save_results(results, args.output)
        
        # Print reasoning for a few examples
        print("\n" + "=" * 80)
        print("SAMPLE REASONING (First 3 Cases):")
        print("=" * 80)
        
        for result in results["results"][:3]:
            print(f"\nCase {result['id']}: {result['snippet'][:60]}...")
            print(f"Tags: {result['user_tags']}")
            print(f"Mapped to: {result['mapped_category']}")
            print(f"Reasoning: {result['reasoning']}")
            print("-" * 80)
    
    finally:
        # Cleanup resources
        mapper.cleanup()


if __name__ == "__main__":
    main()
