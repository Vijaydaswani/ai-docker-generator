from openai import OpenAI
import os, pathlib
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
print("Using OpenAI API Key:", client.api_key[:4]+"..."+client.api_key[-4:])
# Read small code snippets
def read_code(path):
    exts = [".py", ".js", ".ts", ".go", ".java"]
    out = []
    for f in pathlib.Path(path).rglob("*"):
        if f.suffix in exts:
            out.append(f"### {f.name}\n{f.read_text()[:800]}\n")
    return "\n".join(out)[:6000]

# Basic stack detection
def detect_stack(code):
    s = code.lower()
    if "flask" in s or "fastapi" in s: return "Python web app"
    if "express" in s: return "Node.js app"
    if "spring" in s: return "Java app"
    return "Generic app"

# Build prompt
def prompt(code, stack):
    return f"""
Generate a production-ready Dockerfile.
Project type: {stack}
Do not invent files.
Add comments.
Code:
{code}
"""

# LLM call
def make_dockerfile(p):
    r = client.chat.completions.create(
        model="gpt-5.1",
        messages=[{"role":"user","content":p}],
        temperature=0.2
    )
    return r.choices[0].message.content.strip()

# Main
def run():
    project = input("Enter project directory: ").strip()
    code = read_code(project)
    stack = detect_stack(code)
    dockerfile = make_dockerfile(prompt(code, stack))

    out = pathlib.Path(project)/"Dockerfile.ai"
    out.write_text(dockerfile)
    print("\nGenerated:", out, "\n\n", dockerfile)

run()
