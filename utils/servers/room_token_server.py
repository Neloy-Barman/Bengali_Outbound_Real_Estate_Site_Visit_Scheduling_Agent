# server.py
import logging
from livekit import api
from flask import Flask, jsonify
from configs.livekit_cf import (
  LIVEKIT_API_KEY, 
  LIVEKIT_API_SECRET
)

app = Flask(__name__)

@app.route('/getToken')
def getToken():
  token = api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET) \
    .with_identity("identity") \
    .with_name("my name") \
    .with_grants(api.VideoGrants(
        room_join=True,
        room="my-room",
    ))
  jwt_token = token.to_jwt()
  logging.info(f"Generated Token: {jwt_token}")
  return jsonify({"token": jwt_token})

if __name__ == "__main__":
    # host=0.0.0.0 makes it reachable from other machines; remove for local-only
    app.run(host="127.0.0.1", port=5000, debug=True)

  
"""
  Run Script Command: - python -m utils.servers.room_token_server
"""
