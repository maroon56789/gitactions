"""
a small Flask app that reports CPU and memory usage.

"""

import psutil
from flask import Flask, jsonify, request

app = Flask(__name__)

# Logic functions

def get_health_status(cpu_percent):
    """
    Maps a CPU usage percentage to a health status string."
    """
    if cpu_percent < 50:
        return "CHILL"
    elif cpu_percent <= 80:
        return "WORKING HARD"
    else:
        return "ON FIRE"


def get_system_info(private=False):
    """
    Returns a dict with system info. hardware stats are not exposed if private is True.
    """
    if private:
        return {
            "status": "HIDDEN",
            "message": "Hardware stats are hidden by user privacy settings",
        }

    cpu_percent = psutil.cpu_percent(interval=0.1)
    memory_percent = psutil.virtual_memory().percent

    return {
        "cpu_percent": cpu_percent,
        "memory_percent": memory_percent,
        "status": get_health_status(cpu_percent),
    }



# Routes


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the System Resource Monitor!",
        "usage": "Go to /status for system stats, or /status?private=true to hide them.",
    })


@app.route("/status")
def status():
    private = request.args.get("private", "false").lower() == "true"
    return jsonify(get_system_info(private=private))


# Entry point


if __name__ == "__main__":
    app.run()