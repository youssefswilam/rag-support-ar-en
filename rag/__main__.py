"""Ask a question: python -m rag "when will I get my refund?" """
import argparse
import sys

from rag.answer import answer, gemini
from rag.index import Index, default_embed, load_chunks


def main() -> None:
    parser = argparse.ArgumentParser(description="Ask the help documents a question.")
    parser.add_argument("question")
    parser.add_argument("--gemini", action="store_true", help="write the answer with Gemini (needs GEMINI_API_KEY)")
    args = parser.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")
    index = Index(load_chunks(), default_embed())
    result = answer(index, args.question, gemini if args.gemini else None)
    print(result.text)
    if result.sources:
        print("Sources:", ", ".join(result.sources))


if __name__ == "__main__":
    main()
