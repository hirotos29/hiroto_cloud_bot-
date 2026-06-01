from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# 💡 ここに、あなたのMacの「今のNgrokのURL」を入れるんご！
MAC_NGROK_URL = "https://playing-uncrushed-verbally.ngrok-free.dev/local-kick"

@app.route('/kick', methods=['POST'])
def relay_kick():
    data = request.get_json()
    print("🚀 GASから命令を受信したんご！Macに転送するんご:", data)
    
    headers = {
        "ngrok-skip-browser-warning": "69420",
        "Content-Type": "application/json"
    }
    
    try:
        requests.post(MAC_NGROK_URL, json=data, headers=headers, timeout=1)
    except requests.exceptions.Timeout:
        pass
    except Exception as e:
        print("❌ Macへの転送中にエラーが発生したんご:", e)

    return jsonify({"status": "relayed"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
