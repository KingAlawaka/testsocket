import websocket
import json
from smartqc import JWT

def on_close(ws, close_status_code, close_msg):
	print(f"Connection closed: status={close_status_code}, msg={close_msg}")

def on_error(ws, error):
	print("Error:", error)

def on_message(ws, message):
	msg = json.loads(message)
	match msg["type"]:
		case "Authorize":
			print("Server requested authorization.")
			token = JWT.token("3996ea6504b0362e4a9c37733bae14889e7f02fc015a48a5c77925eb86bc5f38", "6uGG2PDLyX37ZzdJdQhLfPD3aQbHkrSbfaCkG3o6in8y")
			authorization = {
				"type": "Authorization",
				"payload": {
					"token": token,
					"filters": [
					]
				}
			}
			ws.send(json.dumps(authorization))
		case "Error":
			print("Error:", msg["payload"])
		case "KeepAlive":
			print("KeepAlive:", msg["payload"])
		case "Success":
			print("Success:", msg["payload"])
		case "Transaction":
			print("Transaction:", msg["payload"])
		case _:
			print("Unknown message:", msg)

def on_open(ws):
	print("Connected to", ws.url)

# ws_url = "ws://172.21.112.1/smartqc/ws"
ws_url = "ws://192.168.1.238/smartqc/ws"
ws = websocket.WebSocketApp(
	ws_url,
	on_open=on_open,
	on_message=on_message,
	on_close=on_close,
	on_error=on_error
)
ws.run_forever()
