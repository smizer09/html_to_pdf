from flask import Flask, request, send_file
from weasyprint import HTML
import io
import tempfile

app = Flask(__name__)

@app.route("/")
def home():
    return {"status": "ok", "message": "HTML to PDF service is running"}

@app.route("/html-to-pdf", methods=["POST"])
def html_to_pdf():
    try:
        html_content = request.json.get("html", "")
        if not html_content:
            return {"error": "Missing 'html' field in JSON"}, 400

        pdf = io.BytesIO()
        HTML(string=html_content).write_pdf(pdf)
        pdf.seek(0)

        return send_file(
            pdf,
            as_attachment=False,
            download_name="output.pdf",
            mimetype="application/pdf"
        )
    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
