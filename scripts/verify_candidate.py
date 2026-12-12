"""Independent ZIP verification, no imports of candidate code."""

import argparse, hashlib, json, os, re, stat, unicodedata, zipfile, shutil
from pathlib import Path, PurePosixPath

CAP = 80_000_000
MAX_FILES = 651


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def sha(p):
    with Path(p).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def hexpin(x):
    need(type(x) is str and re.fullmatch("[0-9a-f]{64}", x), "invalid digest")
    return x


def raw(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def unique(pairs):
    q = {}
    for k, v in pairs:
        need(k not in q, "duplicate JSON key")
        q[k] = v
    return q


def parse(b):
    return json.loads(
        b,
        object_pairs_hook=unique,
        parse_constant=lambda x: (_ for _ in ()).throw(ValueError("nonfinite JSON")),
    )


def namecheck(n):
    need(
        type(n) is str
        and 0 < len(n) <= 512
        and n == unicodedata.normalize("NFC", n)
        and n.isascii(),
        "name",
    )
    p = PurePosixPath(n)
    need(
        not p.is_absolute()
        and str(p) == n
        and all(x not in (".", "..", "") and not x.endswith((".", " ")) for x in p.parts)
        and not re.search(r"[\\:\x00-\x1f]", n),
        "unsafe path",
    )
    need(
        not any(
            x.casefold() in {".git", "__pycache__", ".venv", "credentials", ".netrc", ".env"}
            for x in p.parts
        ),
        "excluded path",
    )
    return n


def verify(zpath, archive_pin, manifest_pin, extract=None):
    zpath = Path(zpath)
    need(
        zpath.is_file()
        and not zpath.is_symlink()
        and zpath.stat().st_size <= CAP
        and sha(zpath) == hexpin(archive_pin),
        "archive pin",
    )
    with zipfile.ZipFile(zpath) as z:
        info = z.infolist()
        need(1 <= len(info) <= MAX_FILES, "member count")
        names = [namecheck(i.filename) for i in info]
        need(
            len(set(names)) == len(names) == len(set(n.casefold() for n in names)),
            "duplicate or case collision",
        )
        ns = set(names)
        for i in info:
            need(
                i.orig_filename == i.filename
                and not i.is_dir()
                and i.create_system == 3
                and stat.S_ISREG(i.external_attr >> 16)
                and not (i.flag_bits & 1)
                and i.compress_type in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED),
                "regular unencrypted file",
            )
            need(
                0 <= i.file_size <= CAP
                and not any(str(p) in ns for p in PurePosixPath(i.filename).parents),
                "member size/path conflict",
            )
        need(
            sum(i.file_size for i in info) <= CAP and "PACKAGE-MANIFEST.json" in ns,
            "uncompressed limit",
        )
        m = z.read("PACKAGE-MANIFEST.json")
        need(digest(m) == hexpin(manifest_pin), "manifest pin")
        q = parse(m)
        need(
            raw(q) == m
            and set(q)
            == {
                "schema",
                "external_transfer_authorized",
                "actual_activation",
                "fixture_only",
                "files",
            }
            and q["schema"] == "clear-d3-portable-v1"
            and q["external_transfer_authorized"] is False
            and q["actual_activation"] is False
            and q["fixture_only"] is True,
            "manifest scope",
        )
        files = q["files"]
        need(type(files) is dict and set(files) | {"PACKAGE-MANIFEST.json"} == ns, "inventory")
        for n, v in files.items():
            namecheck(n)
            need(
                type(v) is dict
                and set(v) == {"sha256", "bytes"}
                and type(v["bytes"]) is int
                and v["bytes"] == z.getinfo(n).file_size,
                "declared bytes",
            )
            need(
                not n.endswith((".key", ".pem", ".p12", ".sqlite3", ".zlib", ".tif", ".grib"))
                and "development-oof" not in n
                and not n.startswith("data/raw/"),
                "forbidden asset",
            )
            b = z.read(n)
            need(len(b) == v["bytes"] and digest(b) == hexpin(v["sha256"]), "member integrity " + n)
        if extract is not None:
            dest = Path(extract)
            need(
                not dest.exists()
                and dest.parent.is_dir()
                and not dest.parent.is_symlink()
                and dest.parent.resolve() == dest.parent.absolute(),
                "new private extraction",
            )
            need(
                shutil.disk_usage(dest.parent).free
                >= 1_000_000_000 + sum(i.file_size for i in info),
                "disk reserve",
            )
            dest.mkdir(mode=0o700)
            try:
                for n in sorted(ns):
                    f = dest / n
                    f.parent.mkdir(parents=True, exist_ok=True)
                    fd = os.open(f, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                    with os.fdopen(fd, "wb") as out:
                        out.write(z.read(n))
                    need(
                        sha(f)
                        == (manifest_pin if n == "PACKAGE-MANIFEST.json" else files[n]["sha256"]),
                        "extracted hash",
                    )
            except BaseException:
                shutil.rmtree(dest)
                raise
    return {
        "archive_sha256": archive_pin,
        "manifest_sha256": manifest_pin,
        "members": len(info),
        "payload_bytes": sum(v["bytes"] for v in files.values()),
        "all_members_verified": True,
        "actual_authorization": False,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("archive", type=Path)
    p.add_argument("--archive-pin", required=True)
    p.add_argument("--manifest-pin", required=True)
    p.add_argument("--extract", type=Path)
    a = p.parse_args()
    print(json.dumps(verify(a.archive, a.archive_pin, a.manifest_pin, a.extract), sort_keys=True))
