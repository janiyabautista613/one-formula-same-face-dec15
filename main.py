#!/usr/bin/env python3
"""Write one reusable AI image formula locking face, style, and light."""
import os
from pathlib import Path

ENTRY = """SAME-FACE FORMULA — MARA VALE
FACE(verbatim):Mara Vale,34,heart face,narrow chin,high cheekbones;almond hazel eyes 1-width apart,thick straight brows,L notch;upturned nose;thin upper/full lower lip;olive skin,pores,nose freckles,mole under R eye;dark centre-part chin bob,silver L streak.
STYLE+LIGHT(verbatim):photoreal 85mm,matte skin,no filter;teal/amber/rust palette only;3200K soft key cam-left 45°,cool rim R hair,low contrast,lifted blacks.
TEMPLATE:[FACE]+[STYLE],{POSE=¾ gaze lens},{OUTFIT=rust top},{SCENE=studio},{CAM=eye-level MCU};fixed seed+approved face-ref high.NEG:lookalike,younger,blue eyes,long hair,gloss,extra moles,neon.Edit {} only;new face=swap FACE block.
SCENES,locks fixed:1 rain night market,rust coat+cup,teal bokeh.2 library table,open atlas.3 rooftop dusk,wind-blown bob,city lights,arms crossed.
CHECK reject any fail:☐notch/streak/mole/spacing same(drift)?☐bob+centre part?☐key L warm,rim R cool(light)?☐teal/amber/rust only(creep)?☐pores,5 fingers,no plastic skin?"""

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
