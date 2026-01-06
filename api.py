from flask import Flask, jsonify, request
import os
from tfvars_parser import load_tfvars, build_payload
import json
from flask import Response

app = Flask(__name__)



@app.route("/payload", methods=["GET"])
def get_payload():
    TFVARS_ROOT = "../projects"
    project = request.args.get("project")
    env = request.args.get("env")

    if not project or not env:
        return jsonify({"error": "project and env required"}), 400

    try:
        payload = build_payload(project, env, TFVARS_ROOT)
        return jsonify(payload)
    except FileNotFoundError as e:
        return jsonify({"error": str(e)}), 404


#example url: http://127.0.0.1:5001/get_simple_payload?file_name=example.tfvars

@app.route("/get_simple_payload", methods=["GET"])
def get_simple_payload():
    file_name = request.args.get("file_name")


    if not file_name:
        return jsonify({"error": "file_name required"}), 400

    try:
        payload = load_tfvars(file_name)
        return Response(
            json.dumps(payload, indent=4),
            mimetype="application/json"
        )
    except FileNotFoundError as e:
        return jsonify({"error": str(e)}), 404


if __name__ == "__main__":
    app.run(port=5001)
