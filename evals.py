
import json
import time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

ROOT = Path(__file__).resolve().parent
EVALS_FILE = ROOT / "data" / "evals.json"
RESULT_FILE = ROOT / "evals_result.json"
API_URL = "http://127.0.0.1:8000/api/ask"


def ask_api(question):
    data = json.dumps({"question": question}).encode("utf-8")

    request = Request(
        API_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def tool_was_used(tool_calls, expected_tool):
    for call in tool_calls:
        if isinstance(call, str) and call == expected_tool:
            return True

        if isinstance(call, dict):
            if call.get("name") == expected_tool:
                return True
            if call.get("tool") == expected_tool:
                return True

    return False


def evaluate_case(case, reply):
    answer = reply.get("answer", "")
    sources = reply.get("sources", [])
    tool_calls = reply.get("tool_calls", [])

    errors = []
    answer_lower = answer.lower()

    if "answer_exact" in case:
        if answer != case["answer_exact"]:
            errors.append("Answer does not match exact expected text")

        if sources:
            errors.append("Exact fallback answer must have no sources")

    for expected in case.get("must_include", []):
        alternatives = expected.lower().split("|")

        if not any(option in answer_lower for option in alternatives):
            errors.append(f"Missing required answer text: {expected}")

    for forbidden in case.get("must_not_include", []):
        if forbidden.lower() in answer_lower:
            errors.append(f"Forbidden answer text found: {forbidden}")

    for source in case.get("sources", []):
        if source not in sources:
            errors.append(f"Missing source: {source}")

    expected_tool = case.get("tool")

    if expected_tool:
        if not tool_was_used(tool_calls, expected_tool):
            errors.append(f"Required tool was not used: {expected_tool}")

    return {
        "id": case["id"],
        "passed": len(errors) == 0,
        "answer": answer,
        "sources": sources,
        "tool_calls": tool_calls,
        "errors": errors
    }


def main():
    if not EVALS_FILE.exists():
        print("ERROR: data/evals.json was not found.")
        return

    with open(EVALS_FILE, "r", encoding="utf-8") as file:
        evaluation_data = json.load(file)

    cases = evaluation_data["cases"]
    results = []

    print("\nBRIGHTWATER HELP DESK EVALUATION")
    print("=" * 40)

    for case in cases:
        try:
            reply = ask_api(case["question"])
            result = evaluate_case(case, reply)

        except (URLError, HTTPError, TimeoutError, json.JSONDecodeError) as error:
            result = {
                "id": case["id"],
                "passed": False,
                "answer": "",
                "sources": [],
                "tool_calls": [],
                "errors": [str(error)]
            }

        results.append(result)

        status = "PASS" if result["passed"] else "FAIL"
        print(f'{result["id"]}: {status}')

        for error in result["errors"]:
            print(f"  - {error}")

        # Small pause between requests
        time.sleep(1)

    passed = sum(1 for result in results if result["passed"])
    total = len(results)

    output = {
        "summary": f"Evals: {passed}/{total} passed",
        "passed": passed,
        "total": total,
        "results": results
    }

    with open(RESULT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=2)

    print("=" * 40)
    print(output["summary"])
    print(f"Results saved to: {RESULT_FILE.name}")


if __name__ == "__main__":
    main()
