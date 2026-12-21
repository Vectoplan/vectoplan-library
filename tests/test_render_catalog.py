"""Verify the bundled assets without a database or network request."""
from pathlib import Path
import json
import re
import struct

ROOT=Path(__file__).resolve().parents[1]/"render_assets"


def test_render_assets_have_measured_metadata():
    files=sorted(ROOT.glob("*.glb"))
    assert {p.stem for p in files}=={p.stem for p in ROOT.glob("*.json")}
    assert len(files)>=36
    names=set()
    species=set()
    for file in files:
        meta=json.loads(file.with_suffix(".json").read_text(encoding="utf-8"))
        assert re.fullmatch("vp-[a-z]{2,20}",meta["id"]) and meta["id"]=="vp-"+file.stem
        assert meta["model"]==file.name and meta["unit"]=="m" and meta["upAxis"]=="Y"
        assert meta["spacing"]>0 and meta["type"] and meta["category"]
        names.add(meta["name"])
        if "species" in meta:
            assert meta["crownDiameter"]>0 and meta["scaleRange"][0]<1<meta["scaleRange"][1]
            species.add(meta["species"])
        with file.open("rb") as stream:
            magic,version,size,length,kind=struct.unpack("<4sIIII",stream.read(20))
            assert magic==b"glTF" and version==2 and size==file.stat().st_size
            pos=json.loads(stream.read(length))["accessors"][0]
        assert pos["count"]==3*meta["triangles"]
        assert pos["min"][1]==0
        for i,k in enumerate(("width","height","depth")):
            assert meta[k]>0 and abs(pos["max"][i]-pos["min"][i]-meta[k])<=.001
    assert len(species)>=16 and len(names)==len(files)
