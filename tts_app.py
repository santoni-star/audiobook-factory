from flask import Flask, request, send_file, jsonify
import asyncio, edge_tts, uuid, os

app = Flask(__name__)
STORAGE_DIR = "storage"
if not os.path.exists(STORAGE_DIR): os.makedirs(STORAGE_DIR)

async def gen(t, v, o):
    c = edge_tts.Communicate(t, v)
    await c.save(o)

@app.route('/voices')
async def get_voices():
    v_mgr = await edge_tts.VoicesManager.create()
    res = v_mgr.find(Locale="uk-UA") + v_mgr.find(Locale="en-US")
    return jsonify([{"ShortName": v["ShortName"], "FriendlyName": v["FriendlyName"], "Gender": v["Gender"]} for v in res])

@app.route('/generate', methods=['POST'])
def generate():
    d = request.json
    f = f"{uuid.uuid4()}.mp3"
    p = os.path.join(STORAGE_DIR, f)
    asyncio.run(gen(d.get('text',''), d.get('voice','uk-UA-PolinaNeural'), p))
    return jsonify({"status": "success", "url": f"/storage/{f}"})

@app.route('/storage/<f>')
def serve(f):
    return send_file(os.path.join(STORAGE_DIR, f), as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)
