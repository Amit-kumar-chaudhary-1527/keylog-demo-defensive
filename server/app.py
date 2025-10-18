from flask import Flask, render_template_string, jsonify
import json, os
from collections import Counter
from dateutil import parser

APP = Flask(__name__)
LOG_FILE = os.path.join(os.path.dirname(__file__), "..", "examples", "sample_log.json")

TEMPLATE = """
<!doctype html>
<title>Keystroke Demo Dashboard</title>
<h2>Keystroke Demo Dashboard (Synthetic)</h2>
<p>Note: this uses synthetic demo data. See ETHICS.md.</p>
<div>
  <strong>Total events:</strong> {{ total }}<br>
  <strong>Unique windows:</strong> {{ windows_count }}<br>
  <strong>Typing bursts (approx):</strong> {{ bursts }}
</div>
<canvas id="freq" width="600" height="200"></canvas>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<script>
const freq = {{ freq_json }};
const labels = Object.keys(freq);
const values = Object.values(freq);
new Chart(document.getElementById('freq').getContext('2d'), {
  type: 'bar',
  data: {
    labels: labels,
    datasets: [{ label: 'Key frequencies', data: values }]
  },
  options: { responsive: true, maintainAspectRatio: false }
});
</script>
"""

def load_log():
    if not os.path.exists(LOG_FILE):
        return {"meta": {}, "events": []}
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def analyze(events):
    total = len(events)
    windows = set(e.get("window") for e in events)
    times = [parser.isoparse(e["timestamp"]) for e in events] if events else []
    bursts = 0
    if times:
        bursts = 1
        for a, b in zip(times, times[1:]):
            if (b - a).total_seconds() > 3:
                bursts += 1
    keys = [e["key"] for e in events]
    freq = Counter(keys)
    simple = {k: v for k, v in freq.items() if len(k) <= 1 and k.isprintable()}
    return {"total": total, "windows_count": len(windows), "bursts": bursts, "freq": simple}

@APP.route("/")
def index():
    data = load_log()
    events = data.get("events", [])
    stats = analyze(events)
    return render_template_string(TEMPLATE,
                                  total=stats["total"],
                                  windows_count=stats["windows_count"],
                                  bursts=stats["bursts"],
                                  freq_json=json.dumps(stats["freq"]))

@APP.route("/api/events")
def api_events():
    return jsonify(load_log())

if __name__ == "__main__":
    APP.run(debug=True, port=5000)
