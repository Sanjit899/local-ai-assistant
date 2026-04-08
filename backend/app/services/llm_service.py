from transformers import pipeline
import torch

# ==============================
# ✅ LOAD MODEL (TinyLlama Chat)
# ==============================
generator = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    device=0 if torch.cuda.is_available() else -1
)


# ==============================
# 🧹 CLEAN RESPONSE
# ==============================
def clean_answer(text):
    text = text.strip()

    # Remove unwanted tokens/sections
    stop_tokens = ["<|assistant|>", "<|user|>", "Context:", "Question:"]
    for token in stop_tokens:
        if token in text:
            text = text.split(token)[0]

    # Remove repeated lines
    lines = text.split("\n")
    seen = set()
    cleaned = []

    for line in lines:
        line = line.strip()
        if line and line not in seen:
            cleaned.append(line)
            seen.add(line)

    text = " ".join(cleaned).strip()

    # 🔥 Remove incomplete endings
    bad_endings = ["of", "and", "the", "in", "to"]
    for ending in bad_endings:
        if text.lower().endswith(" " + ending):
            text = text.rsplit(" ", 1)[0]

    # Ensure proper ending
    if text and not text.endswith("."):
        text += "."

    return text


# ==============================
# 🤖 GENERATE ANSWER
# ==============================
def generate_answer(context, question):

    # 🔥 STRICT PROMPT (ANTI-HALLUCINATION)
    prompt = f"""
<|system|>
You are a strict AI assistant.

Rules:
- Answer ONLY using the given context
- If answer is not in context, say: "Answer not found in document"
- Keep answer very short (1-2 sentences max)
- Do NOT repeat or explain extra
- Do NOT generate questions

<|user|>
Context:
{context}

Question:
{question}

<|assistant|>
"""

    # ==============================
    # ⚡ CONTROLLED GENERATION
    # ==============================
    response = generator(
        prompt,
        max_new_tokens=40,              # 🔥 short & complete
        temperature=0.1,                # 🔥 low randomness
        top_p=0.9,
        repetition_penalty=1.2,
        do_sample=True,
        pad_token_id=generator.tokenizer.eos_token_id,
        eos_token_id=generator.tokenizer.eos_token_id  # 🔥 force stop
    )

    generated_text = response[0]["generated_text"]

    # Remove prompt
    answer = generated_text.replace(prompt, "").strip()

    # Clean answer
    answer = clean_answer(answer)

    return answer