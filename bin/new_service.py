#!/usr/bin/env python3
import json, os, shutil, sys, yaml, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAT = ROOT / "catalog" / "playbooks"
TEMPLATES = ROOT / "scaffold" / "templates"
CONFIGS = ROOT / "configs"

def kebab(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def ask(prompt, default=None, required=False):
    while True:
        val = input(f"{prompt}" + (f" [{default}]" if default else "") + ": ").strip()
        if not val and default: return default
        if not val and required: continue
        return val

def pick_playbooks():
    choices = []
    for f in CAT.glob("*.yaml"):
        with open(f, "r") as fp:
            try:
                data = yaml.safe_load(fp) or []
                for item in data:
                    choices.append(item.get("id"))
            except Exception:
                pass
    print("\nAvailable playbooks:")
    for i, p in enumerate(choices):
        print(f"  [{i}] {p}")
    idx = input("Select comma-separated indices: ").strip()
    if not idx: return []
    out = []
    for s in idx.split(","):
        try: out.append(choices[int(s)])
        except: pass
    return out

def main():
    print("=== MiddlemanFL New Service Wizard ===")
    service_id = kebab(ask("Service id (kebab-case)", required=True))
    template = ask("Template (scraper-micro | listing-builder | demand-miner | content-factory | scout-analyst)", "scraper-micro", True)
    target = ROOT / "apps" / service_id
    if target.exists():
        print("ERROR: app already exists"); sys.exit(2)
    src = TEMPLATES / template
    if not src.exists():
        print("ERROR: unknown template"); sys.exit(2)
    shutil.copytree(src, target)
    # fix manifest
    manp = target / "service.manifest.json"
    man = json.loads(manp.read_text())
    man["id"] = service_id
    # set basic needs
    hb = ask("Needs headless browser? (y/N)", "N").lower().startswith("y")
    man["needs"]["headless_browser"] = hb
    apis = ask("APIs required (comma sep, empty for none)", "").strip()
    man["needs"]["apis"] = [a.strip() for a in apis.split(",") if a.strip()]
    secs = ask("Secrets required (comma sep, empty for none)", "").strip()
    man["needs"]["secrets"] = [a.strip() for a in secs.split(",") if a.strip()]
    # playbooks
    pb = pick_playbooks()
    man["playbooks_supported"] = pb
    manp.write_text(json.dumps(man, indent=2))

    # config stub
    CONFIGS.mkdir(exist_ok=True)
    (CONFIGS / f"{service_id}.yaml").write_text("# fill per your config.schema.json\n")

    print(f"Created {service_id} at {target}")
    print("Next: set secrets in /etc/middlemanfl/secrets.d/, fill configs/, then deploy edge canary.")

if __name__ == "__main__":
    try:
        import yaml  # type: ignore
    except Exception:
        print("This wizard needs PyYAML. Install with: pip install pyyaml")
        sys.exit(1)
    main()
