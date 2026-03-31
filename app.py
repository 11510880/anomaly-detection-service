import time
from flask import Flask, request, jsonify
from detector import detect_anomaly
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

app = Flask(__name__)


@app.route("/detect", methods=["POST"])
def detect():
    try:
        data = request.json.get("data", [])
        logging.info(f"/detect called with {len(data)} data points")

        start = time.time()
        result = detect_anomaly(data)
        latency = time.time() - start

        logging.info(f"/detect completed in {latency:.4f}s")

        return jsonify({"result": result, "latency": latency})

    except Exception as e:
        logging.error(f"/detect error: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route("/detect/batch", methods=["POST"])
def detect_batch():
    try:
        batches = request.json.get("batches", [])
        logging.info(f"/detect/batch called with {len(batches)} batches")

        results = []
        for data in batches:
            result = detect_anomaly(data)
            results.append(result)

        logging.info("/detect/batch completed")

        return jsonify({"results": results})

    except Exception as e:
        logging.error(f"/detect/batch error: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route("/health", methods=["GET"])
def health():
    logging.info("/health check")
    return jsonify({
        "status": "ok",
        "service": "anomaly-detection",
        "version": "1.0"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
