"""Count the merged and open pull requests in Google, Google Cloud, Meta, AWS and Hugging Face repositories (via gh) into tools/bigtech.json.

Run before gen_profile_extra.py:  python3 tools/refresh_bigtech.py
"""
import json
import os
import subprocess
import time

HERE = os.path.dirname(os.path.abspath(__file__))
AUTHOR = "RavSinghChandan"
COMPANIES = {
    "Google": ["google", "google-deepmind", "google-research", "googleapis",
               "jax-ml", "abseil", "tensorflow"],
    "Google Cloud": ["GoogleCloudPlatform"],
    "Meta": ["facebookresearch", "facebook", "meta-llama", "meta-pytorch", "meta"],
    "AWS": ["aws", "awslabs", "aws-samples", "amazon-science", "boto"],
    "Hugging Face": ["huggingface"],
}


def search(owners, state):
    """Repository names of the author's PRs in the given organisations (one search call, retried on a rate limit)."""
    flag = "--merged" if state == "merged" else "--state=open"
    cmd = ["gh", "search", "prs", "--author", AUTHOR, "--owner", ",".join(owners), flag, "--limit", "200",
           "--json", "repository", "-q", ".[].repository.name"]
    for wait in (0, 30, 90, 180):
        time.sleep(wait)
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0:
            return res.stdout.split()
        if "rate limit" not in res.stderr.lower():
            break
    raise SystemExit(f"gh search failed: {res.stderr.strip()[:200]}")


def main():
    data = {}
    for company, owners in COMPANIES.items():
        merged = {}
        for repo in search(owners, "merged"):
            merged[repo] = merged.get(repo, 0) + 1
        open_n = len(search(owners, "open"))
        data[company] = {"merged": dict(sorted(merged.items(), key=lambda kv: (-kv[1], kv[0]))), "open": open_n}
    with open(os.path.join(HERE, "bigtech.json"), "w") as fh:
        json.dump(data, fh, indent=2)
        fh.write("\n")
    print({c: (sum(v["merged"].values()), v["open"]) for c, v in data.items()})


if __name__ == "__main__":
    main()
