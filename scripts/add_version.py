"""Agrega una versión nueva al principio de source.json (la primera es la que SideStore instala)."""
import json, sys, datetime

path, bundle_id, version, build, url, size, min_os = sys.argv[1:8]
with open(path, encoding="utf-8") as f:
    src = json.load(f)
app = next(a for a in src["apps"] if a["bundleIdentifier"] == bundle_id)
app["versions"] = [v for v in app["versions"] if not (v["version"] == version and v.get("buildVersion") == build)]
app["versions"].insert(0, {
    "version": version,
    "buildVersion": build,
    "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "localizedDescription": f"Version {version} ({build})",
    "downloadURL": url,
    "size": int(size),
    "minOSVersion": min_os,
})
with open(path, "w", encoding="utf-8") as f:
    json.dump(src, f, ensure_ascii=False, indent=2)
    f.write("\n")
