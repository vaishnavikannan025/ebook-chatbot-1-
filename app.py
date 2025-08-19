from flask import Flask, request, jsonify, render_template
import PyPDF2

app = Flask(__name__)

EBOOK_PATH = "DEFORESTATION.pdf"

# Load ebook text
def load_ebook(pdf_path):
    try:
        with open(pdf_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            text = ''
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + '\n'
        return text
    except Exception as e:
        return f"Error loading eBook: {e}"

ebook_text = load_ebook(EBOOK_PATH)

# Search in eBook
def search_ebook(ebook_text, user_query):
    user_query = user_query.lower()
    lines = ebook_text.split('\n')
    keywords = user_query.split()

    scored_lines = []
    for line in lines:
        line_lower = line.lower()
        score = sum(1 for kw in keywords if kw in line_lower)
        if score > 0:
            scored_lines.append((line.strip(), score))

    if scored_lines:
        scored_lines.sort(key=lambda x: x[1], reverse=True)
        top_lines = [line for line, score in scored_lines[:3]]
        return "\n\n".join(top_lines)
    else:
        return "Sorry, I couldn't find that in the eBook."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    query = data.get("query", "")
    response = search_ebook(ebook_text, query)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
