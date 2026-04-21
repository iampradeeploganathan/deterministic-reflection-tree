from flask import Flask, render_template, request
import json
import os
from datetime import datetime
import uuid

app = Flask(__name__)

TREE_FILE = "tree/reflection-tree.json"
LOG_FILE = "log.json"

# ---------- LOAD TREE ----------
with open(TREE_FILE, "r", encoding="utf-8") as f:
    tree = json.load(f)


# ---------- LOG HELPERS ----------
def load_logs():
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_logs(data):
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def save_session(path, summary):
    data = load_logs()

    entry = {
        "session_id": str(uuid.uuid4()),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "path": path,
        "summary": summary
    }

    data.append(entry)
    save_logs(data)


# ---------- TREE HELPERS ----------
def get_node(node_id):
    return tree.get(node_id)


def apply_signal(state, signal):
    if not signal:
        return

    try:
        axis, pole = signal.split(":")
    except ValueError:
        return

    if axis not in state:
        state[axis] = {}

    state[axis][pole] = state[axis].get(pole, 0) + 1


def evaluate_decision(node, answers):
    for rule in node.get("rules", []):
        cond = rule.get("if_answer_in", {})
        source_node = cond.get("node")
        values = cond.get("values", [])

        if answers.get(source_node) in values:
            return rule.get("go_to")

    return node.get("default_next")


def auto_advance(node_id, answers, state):
    while True:
        node = get_node(node_id)

        if node is None:
            return None

        apply_signal(state, node.get("signal"))

        if node["type"] == "decision":
            node_id = evaluate_decision(node, answers)
        else:
            return node_id


def dominant(state, axis):
    poles = state.get(axis, {})
    if not poles:
        return "balanced"
    return max(poles.items(), key=lambda x: x[1])[0]


def build_summary_text(state):
    a1 = dominant(state, "axis1")
    a2 = dominant(state, "axis2")
    a3 = dominant(state, "axis3")

    lines = []

    if a1 == "internal" and a2 == "contribution":
        lines.append("You stayed close to action and focused on what you could add.")
    elif a1 == "external" and a2 == "entitlement":
        lines.append("The day pulled your attention outward, and your focus stayed on what wasn’t coming back.")
    elif a1 == "internal":
        lines.append("You stayed relatively close to action instead of giving the whole moment to circumstances.")
    else:
        lines.append("You moved between reacting to the situation and shaping your next move.")

    if a3 == "wide":
        lines.append("Your attention included other people or the broader outcome.")
    elif a3 == "narrow":
        lines.append("Your attention stayed mostly on your own situation.")
    else:
        lines.append("Your attention moved between yourself and the wider context.")

    lines.append("Noticing these patterns gives you a place to shift from tomorrow.")

    return " ".join(lines)


def calculate_progress(node_id):
    progress_map = {
        "START": 0,
        "A1_Q1": 5,
        "A1_D": 10,
        "A1_Q2_HIGH": 15,
        "A1_Q2_LOW": 15,
        "A1_REFLECT_HIGH": 20,
        "A1_REFLECT_HIGH_2": 25,
        "A1_REFLECT_LOW": 20,
        "A1_REFLECT_LOW_2": 25,
        "BRIDGE_1_2": 30,
        "A2_Q1": 40,
        "A2_D": 45,
        "A2_Q2_HIGH": 50,
        "A2_Q2_LOW": 50,
        "A2_REFLECT_HIGH": 55,
        "A2_REFLECT_HIGH_2": 60,
        "A2_REFLECT_LOW": 55,
        "A2_REFLECT_LOW_2": 60,
        "BRIDGE_2_3": 70,
        "A3_Q1": 80,
        "A3_Q2": 85,
        "A3_REFLECT_WIDE": 90,
        "A3_REFLECT_WIDE_2": 95,
        "A3_REFLECT_NARROW": 90,
        "A3_REFLECT_NARROW_2": 95,
        "SUMMARY": 100
    }

    return progress_map.get(node_id, 0)


# ---------- MAIN ROUTE ----------
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        node_id = "START"
        answers = {}
        state = {}
    else:
        node_id = request.form.get("current_node_id")
        answers = json.loads(request.form.get("answers_json", "{}"))
        state = json.loads(request.form.get("state_json", "{}"))

        node = get_node(node_id)
        if node is None:
            return f"Error: Node '{node_id}' not found."

        if node["type"] == "question":
            ans = request.form.get("answer")
            answers[node_id] = ans

            if ans not in node["next"]:
                return f"Error: Answer '{ans}' not mapped in node '{node_id}'."

            node_id = node["next"][ans]

        elif node["type"] in ["reflection", "bridge", "start"]:
            node_id = node.get("next")
            if not node_id:
                return f"Error: Node '{node_id}' missing next."

    node_id = auto_advance(node_id, answers, state)

    if node_id is None:
        return "Error: Invalid path."

    node = get_node(node_id)

    if node is None:
        return f"Error: Final node '{node_id}' not found."

    text = node.get("text", "")
    for k, v in answers.items():
        text = text.replace(f"{{{k}.answer}}", v)

    if node["type"] == "summary":
        text = build_summary_text(state)
        full_path = " || ".join([f"{k}:{v}" for k, v in answers.items()])
        save_session(full_path, text)

    return render_template(
        "index.html",
        node=node,
        node_id=node_id,
        text=text,
        answers_json=json.dumps(answers),
        state_json=json.dumps(state),
        progress=calculate_progress(node_id)
    )


# ---------- DASHBOARD ROUTE ----------
@app.route("/dashboard")
def dashboard():
    sessions = load_logs()

    freq = {}

    for entry in sessions:
        path = entry.get("path", "")
        if not path:
            continue

        steps = path.split(" || ")
        for step in steps:
            if ":" in step:
                answer = step.split(":", 1)[1].strip()
                freq[answer] = freq.get(answer, 0) + 1

    labels = list(freq.keys())
    values = list(freq.values())

    return render_template(
        "dashboard.html",
        total=len(sessions),
        labels=labels,
        values=values,
        sessions=sessions
    )


if __name__ == "__main__":
    app.run(debug=True)