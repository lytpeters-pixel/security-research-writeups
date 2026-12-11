"""Recompute the comparisons cited by the research notes."""

from collections import Counter
import json
from pathlib import Path


def load(evidence, filename):
    return json.loads((evidence / filename).read_text(encoding="utf-8"))


def summarize(evidence):
    baseline = load(evidence, "headers-baseline.json")
    hardened = load(evidence, "headers-hardened.json")
    handshake = load(evidence, "tls-handshake.json")
    api = {row["case"]: row["observed"] for row in load(evidence, "api-observations.json")}
    denied = api["other_member_denied"]
    absent = api["missing_record"]

    return {
        "headers": {
            "baseline": dict(Counter(check["status"] for check in baseline["checks"])),
            "hardened": dict(Counter(check["status"] for check in hardened["checks"])),
        },
        "tls": {
            "evidence_source": handshake["source"],
            "verified": handshake["verified"],
            "identity": handshake["identity"],
            "protocol": handshake["negotiated_protocol"],
            "cipher": handshake["negotiated_cipher"],
        },
        "api": {
            "denied_record_status": denied["status"],
            "absent_record_status": absent["status"],
            "captured_bodies_equal": denied["body"] == absent["body"],
            "captured_headers_equal": denied["headers"] == absent["headers"],
        },
    }


def main():
    evidence = Path(__file__).resolve().parents[1] / "evidence"
    print(json.dumps(summarize(evidence), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
