import boto3
from flask import Flask, request, render_template_string

app = Flask(__name__)
BUCKET = "pavan-uploads-2026-481"
s3 = boto3.client("s3", region_name="ap-southeast-2")

PAGE = """
<h2>File Upload to S3</h2>
<form method="post" enctype="multipart/form-data">
  <input type="file" name="file" required>
  <button type="submit">Upload</button>
</form>
<p>{{ message }}</p>
"""

@app.route("/", methods=["GET", "POST"])
def upload():
    message = ""
    if request.method == "POST":
        f = request.files["file"]
        s3.upload_fileobj(f, BUCKET, f.filename)
        message = "Uploaded: " + f.filename
    return render_template_string(PAGE, message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
