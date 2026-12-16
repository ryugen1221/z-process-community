"""Validate a workflow and optionally process local photos."""
import argparse
import json
from pathlib import Path

from clients.zp_client import tool


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("workflow", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("photos", nargs="*", type=Path)
    args = parser.parse_intermixed_args()
    workflow = json.loads(args.workflow.read_text(encoding="utf-8"))
    if bool(args.photos) != bool(args.out):
        parser.error("Provide both --out and photos, or neither")
    check = tool("workflow.check", workflow=workflow)
    print(json.dumps(check, ensure_ascii=False))
    if not check.get("ok"):
        raise SystemExit(1)
    if args.photos:
        paths = [str(p.resolve(strict=True)) for p in args.photos]
        args.out.mkdir(parents=True, exist_ok=True)
        result = tool("workflow.run", workflow=workflow, inputs=paths,
                      output_folder=str(args.out.resolve()))
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
