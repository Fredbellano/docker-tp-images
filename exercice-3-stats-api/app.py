from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/stats')
def get_stats():
    data = [10, 20, 30, 40, 50]
    stats = {
        "count": len(data),
        "sum": sum(data),
        "average": sum(data) / len(data)
    }
    return jsonify(stats)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)

@app.route('/api/stats/median', methods=['POST'])
def calculate_median():
    data = sorted(request.json.get('numbers', []))
    n = len(data)

    if n == 0:
        return jsonify({'error': 'No data provided'}), 400

    if n % 2 == 0:
        median = (data[n//2 - 1] + data[n//2]) / 2
    else:
        median = data[n//2]

    return jsonify({'median': median})