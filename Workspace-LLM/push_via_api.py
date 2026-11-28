import base64
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request

OWNER = "WarriorMFY"
REPO = "SkillAssessment"
BRANCH = "main"
BASE = "affe2760b996219f88fb9a7a82e28c842d556468"
API = f"https://api.github.com/repos/{OWNER}/{REPO}"


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args], encoding="utf-8").strip()


def git_bytes(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


TOKEN = subprocess.check_output(["gh", "auth", "token"], text=True).strip()


def api(method, path, data=None):
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(
        API + path,
        data=body,
        method=method,
        headers={
            "Authorization": f"token {TOKEN}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "qoder-push",
            "Content-Type": "application/json",
        },
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            if attempt == 3:
                raise RuntimeError(f"{method} {path} -> {exc.code}: {detail}")
            time.sleep(2)
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2)


def commit_message(sha):
    raw = git_bytes("cat-file", "commit", sha).decode("utf-8")
    _headers, message = raw.split("\n\n", 1)
    return message


def main():
    remote = api("GET", f"/git/ref/heads/{BRANCH}")["object"]["sha"]
    if remote != BASE:
        print(f"remote moved: {remote} != {BASE}")
        sys.exit(1)

    commits = git("rev-list", "--reverse", f"{BASE}..HEAD").splitlines()
    print("commits:", len(commits))

    parent = remote
    base_tree = api("GET", f"/git/commits/{remote}")["tree"]["sha"]
    blob_cache = {}

    for sha in commits:
        tree = git("rev-parse", f"{sha}^{{tree}}")
        local_parent = git("rev-parse", f"{sha}^")
        if local_parent != parent:
            print(f"parent mismatch {sha}: {local_parent} != {parent}")
            sys.exit(1)

        meta = git(
            "log", "-1",
            "--format=%an%x00%ae%x00%aI%x00%cn%x00%ce%x00%cI",
            sha,
        ).split("\0")
        message = commit_message(sha)

        entries = []
        diff = git("diff-tree", "--no-commit-id", "--name-status", "-r", sha)
        for line in diff.splitlines():
            status, path = line.split("\t", 1)
            if status.startswith("D"):
                entries.append({"path": path, "mode": "100644", "type": "blob", "sha": None})
                continue
            blob = git("rev-parse", f"{sha}:{path}")
            if blob not in blob_cache:
                content = base64.b64encode(git_bytes("cat-file", "blob", blob)).decode("ascii")
                created = api("POST", "/git/blobs", {"content": content, "encoding": "base64"})
                if created["sha"] != blob:
                    print(f"blob mismatch {path}: {created['sha']} != {blob}")
                    sys.exit(1)
                blob_cache[blob] = created["sha"]
            mode = git("ls-tree", sha, "--", path).split()[0]
            entries.append({"path": path, "mode": mode, "type": "blob", "sha": blob})

        new_tree = api("POST", "/git/trees", {"base_tree": base_tree, "tree": entries})["sha"]
        if new_tree != tree:
            print(f"tree mismatch {sha}: {new_tree} != {tree}")
            sys.exit(1)

        payload = {
            "message": message,
            "tree": new_tree,
            "parents": [parent],
            "author": {"name": meta[0], "email": meta[1], "date": meta[2]},
            "committer": {"name": meta[3], "email": meta[4], "date": meta[5]},
        }
        created_commit = api("POST", "/git/commits", payload)["sha"]
        print(f"{sha[:7]} -> {created_commit[:7]}")
        if created_commit != sha:
            print("commit sha mismatch; stop before updating ref")
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            sys.exit(1)

        parent = created_commit
        base_tree = new_tree

    api("PATCH", f"/git/refs/heads/{BRANCH}", {"sha": parent, "force": False})
    print("remote updated:", parent)


if __name__ == "__main__":
    main()
