from flask import Flask, Response
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

events = []

@app.route("/push-event", methods=["POST"])
def push_event():
    from flask import request
    data = request.json
    events.append(data)
    return {"status": "ok"}

@app.route("/api/cdc-stream")
def stream():
    def event_stream():
        last_index = 0
        while True:
            if len(events) > last_index:
                data = events[last_index]
                last_index += 1
                yield f"data: {json.dumps(data)}\n\n"
    return Response(event_stream(), content_type="text/event-stream")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)