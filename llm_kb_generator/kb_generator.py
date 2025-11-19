import json

def generate_kb(faqs, output_file):
    with open(output_file, "w") as f:
        for q, a in faqs.items():
            f.write(f"## Q: {q}\nA: {a}\n\n")

if __name__ == "__main__":
    sample_faqs = {
        "How to reset password?": "Go to settings → security → reset.",
        "What models are supported?": "LLMs v1, v2, and v3."
    }
    generate_kb(sample_faqs, "knowledge_base.md")
