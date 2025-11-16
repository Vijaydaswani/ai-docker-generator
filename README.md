# ai-docker-generator

A small multi-language sample repo with a helper AI script to generate Dockerfiles.

This repository contains minimal example apps in Java (Spring Boot), Node (Express), and Python (FastAPI and Flask), plus a helper script `generateDockerfile.py` that uses the OpenAI API to create a Dockerfile tailored to a project's code.

## Repository layout

- `generateDockerfile.py` - AI-powered helper that reads project source files and uses the OpenAI API to generate a Dockerfile saved as `Dockerfile.ai` in the target project directory.
- `java-spring-app/` - Simple Spring Boot app.
- `node-express-app/` - Small Express API.
- `python-fastapi-app/` - Minimal FastAPI app.
- `python-flask-app/` - Minimal Flask app.

## generateDockerfile.py (AI agent)

What it does
- Scans the specified project directory for small code snippets (.py, .js, .ts, .go, .java).
- Detects the stack (basic heuristic: FastAPI/Flask -> Python web app, Express -> Node.js, Spring -> Java).
- Builds a prompt containing the code and asks an OpenAI model to generate a production-ready Dockerfile; writes output to `<project>/Dockerfile.ai`.

Important notes / prerequisites
- Python 3.8+ and the dependencies in `requirement.txt` installed (it should include `openai` and `python-dotenv`).
- You must provide an OpenAI API key via an `.env` file or environment variable named `OPENAI_API_KEY`. The script uses `python-dotenv` so an `.env` file at the repo root with `OPENAI_API_KEY=sk-...` will work.
- The script will print a preview and write `Dockerfile.ai` next to the project folder you provide.
- The script tries not to invent files and includes comments in the generated Dockerfile, but always review outputs before using in production.

Usage example

1. Install dependencies (from repo root):

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirement.txt
```

2. Create a `.env` file (or set the env var):

```bash
echo "OPENAI_API_KEY=sk-..." > .env
```

3. Run the generator and follow the prompt to enter a project directory (e.g. `node-express-app`):

```bash
python generateDockerfile.py
# When prompted: Enter project directory: node-express-app
```

After success you'll find `node-express-app/Dockerfile.ai`.

Security & cost
- The script sends snippets of your code to the OpenAI API. Do not send secrets or private keys.
- API calls may incur cost depending on your OpenAI plan.

## How to run the sample apps

Below are minimal steps to run each sample locally.

### Java - Spring Boot

Requirements: Maven and Java 11+ installed.

```bash
cd java-spring-app
mvn spring-boot:run
# or to build and run jar:
mvn package
java -jar target/*.jar
# then: curl http://localhost:8080/hello
```

### Node - Express

```bash
cd node-express-app
npm install
npm start
# defaults to port 3000
# then: curl http://localhost:3000/hello
```

### Python - FastAPI

Requirements: Python 3.8+.

```bash
cd python-fastapi-app
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
# then: curl http://localhost:8000/hello
```

### Python - Flask

```bash
cd python-flask-app
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
# then: curl http://localhost:5000/hello
```

## Running with Docker (example)

If you generated `Dockerfile.ai` for a project, a typical build / run workflow is:

```bash
# from repo root (or project folder)
docker build -f node-express-app/Dockerfile.ai -t my-node-app:ai node-express-app
docker run -p 3000:3000 my-node-app:ai
# adjust ports depending on the app (Spring Boot 8080, FastAPI 8000, Flask 5000)
```

## Notes about the "AI agent"

The `generateDockerfile.py` script is a simple AI agent: it builds a small context from your code and asks a hosted LLM to produce a Dockerfile. It's intended as a developer convenience to speed up creating sensible Dockerfiles for small demo projects. Always review and adapt the generated Dockerfile for security, performance, and production constraints.

## Contributing / Next steps

- Add more project-specific templates or heuristics if you want stricter, deterministic Dockerfiles.
- Add tests that validate generated Dockerfiles build the corresponding images in CI (optional).

---
