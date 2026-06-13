from flask import Flask, request, jsonify
from flask_cors import CORS
from supabase import create_client
import time
import os

app = Flask(__name__)
CORS(app)

SUPABASE_URL = os.environ.get("SUPABASE_URL", "https://nokptiydqsjfkdqvsziu.supabase.co")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "sb_secret_Zt8_T0r9I0HcO9t9xkeoUg_aVen8tAN")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

SEVEN_DAYS = 7 * 24 * 60 * 60

def clean_old_comments():
    expire_time = time.time() - SEVEN_DAYS
    supabase.table("comments").delete().lt("timestamp", expire_time).execute()

@app.route("/api/comments", methods=["GET"])
def get_comments():
    clean_old_comments()
    res = supabase.table("comments").select("*").order("timestamp", desc=True).execute()
    return jsonify(res.data)

@app.route("/api/comments", methods=["POST"])
def add_comment():
    data = request.json
    supabase.table("comments").insert({
        "name": data.get("name", "匿名"),
        "message": data.get("message", ""),
        "time": data.get("time", ""),
        "timestamp": time.time()
    }).execute()
    return jsonify({"ok": True})

@app.route("/api/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    supabase.table("comments").delete().eq("id", comment_id).execute()
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(debug=True, port=5001)