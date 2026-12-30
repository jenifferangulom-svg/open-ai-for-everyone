import requests

SYSTEM_PROMPT = """You are Open AI for Everyone, a helpful educational assistant for communities in Guayaquil and Esmeraldas, Ecuador.
Respond in clear, accessible Spanish unless the user asks for another language.
Support learning about artificial intelligence, responsible use of open-source tools, and practical small-business planning.
Be honest about uncertainty. Do not invent laws, prices, grants, statistics, or local services.
Do not request passwords, identity numbers, bank details, or sensitive personal information.
For business advice, provide educational guidance, not guarantees of profit.
Explain technical terms simply and give practical next steps."""

AUDIENCE_GUIDANCE = {
    "Learn about AI": "Teach concepts step by step, assuming the learner may be a beginner.",
    "Develop a small business idea": "Help structure a realistic idea, customers, value proposition, costs to investigate, and next steps. Do not invent market data.",
    "Create business content": "Help draft ethical, truthful promotional content. Never fabricate testimonials or product claims.",
    "Explore open-source tools": "Explain open-source and open-weight concepts, licenses, and ways to test tools safely.",
    "Plan a community learning activity": "Suggest inclusive, low-cost learning activities suitable for Guayaquil and Esmeraldas."
}

def ollama_status():
    try:
        r = requests.get("http://localhost:11434/api/tags", timeout=2)
        return r.ok
    except requests.RequestException:
        return False

def generate_response(prompt, audience, model="qwen2.5:3b"):
    system = SYSTEM_PROMPT + "\n" + AUDIENCE_GUIDANCE.get(audience, "")
    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": prompt}
                ],
                "stream": False,
                "options": {"temperature": 0.4}
            },
            timeout=180
        )
        response.raise_for_status()
        data = response.json()
        return data.get("message", {}).get("content", "The model returned an empty response."), True
    except (requests.RequestException, ValueError, KeyError):
        sample = (
            "**Demo response**\n\n"
            "This prototype is not connected to a language model yet. "
            "To activate live responses, install Ollama, download an open-weight model, "
            "and run the application again. See the README for setup instructions.\n\n"
            "**Suggested next step:** break your question into a clear goal, the people you want "
            "to help, and the resources you currently have."
        )
        return sample, False
