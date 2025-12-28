from flask import Flask, jsonify

app = Flask(__name__)

airports = {
    "EFHK": {
        "Name": "Helsinki-Vantaa Airport",
        "Location": "Helsinki"
    }
}

@app.route('/airport/<icao>', methods=['GET'])
def get_airport(icao):
    icao = icao.upper()
    if icao in airports:
        return jsonify({
            "ICAO": icao,
            "Name": airports[icao]["Name"],
            "Location": airports[icao]["Location"]
        })
    else:
        return jsonify({"error": "Airport not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
