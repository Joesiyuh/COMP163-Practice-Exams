import io
import json
import os
import random
import subprocess
import sys
import tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# ... [KEEP QUESTION_BANK AND HTML_TEMPLATE UNCHANGED HERE] ...


# ==============================================================================
# SAFE MULTI-USER EXECUTION ENGINE (ISOLATED SUBPROCESS + TIMEOUT)
# ==============================================================================
RUNNER_WRAPPER = """
import io, json, sys
from contextlib import redirect_stdout
from unittest.mock import patch

with open("__test_meta__.json", "r", encoding="utf-8") as f:
    meta = json.load(f)

inputs = iter(meta["inputs"])
def fake_input(prompt=""):
    try:
        return next(inputs)
    except StopIteration:
        raise EOFError("Program asked for more inputs than expected.")

out = io.StringIO()
try:
    with patch("builtins.input", side_effect=fake_input), redirect_stdout(out):
        exec(compile(meta["code"], "<student_submission>", "exec"), {"__name__": "__main__"})
    print(json.dumps({"ok": True, "stdout": out.getvalue()}))
except Exception as exc:
    print(json.dumps({"ok": False, "error": f"{type(exc).__name__}: {exc}"}))
"""


def evaluate_submission(question_id: str, user_code: str) -> dict:
    question = next((q for q in QUESTION_BANK if q["id"] == question_id), None)
    if not question:
        return {"error": "Question not found."}

    if question["mode"] == "harness":
        harness = question["harness"]
        full_code = (
            harness.replace("{USER_CODE}", user_code)
            if "{USER_CODE}" in harness
            else f"{user_code}\n\n{harness}"
        )
    else:
        full_code = user_code

    results = []
    all_passed = True

    for idx, test in enumerate(question["tests"], start=1):
        with tempfile.TemporaryDirectory() as tmpdir:
            for fname, content in test.get("files", {}).items():
                with open(os.path.join(tmpdir, fname), "w", encoding="utf-8") as f:
                    f.write(content)

            meta_path = os.path.join(tmpdir, "__test_meta__.json")
            runner_path = os.path.join(tmpdir, "__runner__.py")

            with open(meta_path, "w", encoding="utf-8") as f:
                json.dump({"inputs": test["inputs"], "code": full_code}, f)
            with open(runner_path, "w", encoding="utf-8") as f:
                f.write(RUNNER_WRAPPER)

            try:
                proc = subprocess.run(
                    [sys.executable, "__runner__.py"],
                    cwd=tmpdir,
                    capture_output=True,
                    text=True,
                    timeout=3.0,  # Kills infinite loops after 3 seconds
                )
                expected = test["expected"].rstrip("\n")
                if proc.returncode != 0:
                    all_passed = False
                    actual = proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else "Runtime Error"
                    passed = False
                else:
                    payload = json.loads(proc.stdout.strip().splitlines()[-1])
                    if payload["ok"]:
                        actual = payload["stdout"].rstrip("\n")
                        passed = actual == expected
                    else:
                        actual = payload["error"]
                        passed = False
                    if not passed:
                        all_passed = False
            except subprocess.TimeoutExpired:
                all_passed = False
                expected = test["expected"].rstrip("\n")
                actual = "TimeoutError: Code took longer than 3 seconds (check for infinite loops)."
                passed = False

            results.append({
                "case": idx,
                "inputs": test["inputs"],
                "files": test.get("files", {}),
                "expected": expected,
                "actual": actual,
                "passed": passed,
            })

    return {
        "question_id": question_id,
        "all_passed": all_passed,
        "results": results,
    }


# ==============================================================================
# MULTI-THREADED CLOUD HTTP SERVER
# ==============================================================================
class AssessmentHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode("utf-8"))
        elif self.path == "/api/quiz":
            sample = random.sample(QUESTION_BANK, k=20)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(sample).encode("utf-8"))
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == "/api/grade":
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            result = evaluate_submission(body.get("question_id", ""), body.get("code", ""))
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(result).encode("utf-8"))
        else:
            self.send_error(404)


def main():
    port = int(os.environ.get("PORT", 8163))
    server = ThreadingHTTPServer(("0.0.0.0", port), AssessmentHandler)
    print(f"COMP 163 Assessment Server listening on 0.0.0.0:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()