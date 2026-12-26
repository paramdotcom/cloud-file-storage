from flask import Flask, render_template, jsonify, send_file, abort, request
from app.aws_config import s3, BUCKET_NAME
from io import BytesIO
from botocore.exceptions import ClientError

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/s3-files")
def s3_files():
    response = s3.list_objects_v2(Bucket=BUCKET_NAME)

    files = []

    for obj in response.get("Contents", []):
        files.append({
            "filename": obj["Key"],
            "size": round(obj["Size"] / 1024, 2)
        })

    return jsonify(files)

@app.route("/download/<path:filename>")
def download_file(filename):
    try:
        response = s3.get_object(
            Bucket=BUCKET_NAME,
            Key=filename
        )

        file_data = response["Body"].read()

        return send_file(
            BytesIO(file_data),
            download_name=filename.split("/")[-1],
            as_attachment=True
        )

    except ClientError as error:
        error_code = error.response["Error"]["Code"]

        if error_code in ["NoSuchKey", "404"]:
            abort(404)

        raise

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file selected"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    s3.upload_fileobj(
        file,
        BUCKET_NAME,
        file.filename
    )

    return jsonify({
        "message": "File uploaded successfully!",
        "filename": file.filename
    })
@app.route("/delete/<path:filename>", methods=["DELETE"])
def delete_file(filename):
    try:
        s3.delete_object(
            Bucket=BUCKET_NAME,
            Key=filename
        )

        return jsonify({
            "message": "File deleted successfully!",
            "filename": filename
        })

    except ClientError as error:
        return jsonify({
            "error": "Unable to delete file"
        }), 500