from flask import Flask, render_template
import psutil
import socket
import time

app = Flask(__name__)

@app.route("/")
def home():

    cpu = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()

    disk = psutil.disk_usage("/")

    hostname = socket.gethostname()

    uptime_seconds = time.time() - psutil.boot_time()

    uptime_hours = round(uptime_seconds / 3600, 2)

    system_info = {
        "hostname": hostname,
        "cpu": cpu,
        "memory": memory.percent,
        "disk": disk.percent,
        "uptime": uptime_hours
    }

    return render_template(
        "index.html",
        info=system_info
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=6001, debug=True)
