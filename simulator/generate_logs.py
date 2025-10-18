import json, random, os
from datetime import datetime, timedelta

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "examples")
os.makedirs(OUT_DIR, exist_ok=True)
OUT = os.path.join(OUT_DIR, "sample_log.json")

windows = [
    "Microsoft Word - report.docx",
    "Chrome - Gmail",
    "VSCode - project",
    "Notepad",
    "Terminal"
]

sample_sentences = [
    "hello this is a test message",
    "password: ********",
    "today's meeting at 4pm",
    "running system diagnostics",
    "sample input for demo"
]

def make_event(ts, win, text_chunk):
    events = []
    t = ts
    for ch in text_chunk:
        events.append({
            "timestamp": t.isoformat(),
            "window": win,
            "key": ch,
        })
        t = t + timedelta(milliseconds=random.randint(80, 300))
    return events, t

def generate(n_bursts=40):
    t = datetime.utcnow() - timedelta(minutes=10)
    all_events = []
    for _ in range(n_bursts):
        win = random.choice(windows)
        sentence = random.choice(sample_sentences)
        chunk = list(sentence)
        if random.random() < 0.2:
            idx = random.randint(0, max(0, len(chunk)-1))
            chunk.insert(idx, "<BACKSPACE>")
        evs, t = make_event(t, win, chunk)
        all_events.extend(evs)
        t = t + timedelta(seconds=random.randint(5, 40))
    return all_events

if __name__ == "__main__":
    events = generate()
    meta = {
        "generated_at": datetime.utcnow().isoformat(),
        "note": "synthetic keystroke log for demo. No real key capture."
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"meta": meta, "events": events}, f, indent=2)
    print(f"Generated {len(events)} synthetic keystroke events -> {OUT}")
