# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/janiyabautista613/one-formula-same-face-dec15/rank.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/janiyabautista613/one-formula-same-face-dec15/reward.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A 999-character reusable AI image formula: Mara Vale's face (brow notch, silver streak, mole, eye spacing), a teal/amber/rust photoreal style, and a warm 3200K camera-left key stay locked verbatim while pose, outfit, scene, and camera change through fill-in slots — proven in three scenes and guarded by a reject-if-fail checklist for likeness drift, light mismatch, and palette creep. Swap only the FACE block to reuse it for a new character.

## Entry

```
SAME-FACE FORMULA — MARA VALE
FACE(verbatim):Mara Vale,34,heart face,narrow chin,high cheekbones;almond hazel eyes 1-width apart,thick straight brows,L notch;upturned nose;thin upper/full lower lip;olive skin,pores,nose freckles,mole under R eye;dark centre-part chin bob,silver L streak.
STYLE+LIGHT(verbatim):photoreal 85mm,matte skin,no filter;teal/amber/rust palette only;3200K soft key cam-left 45°,cool rim R hair,low contrast,lifted blacks.
TEMPLATE:[FACE]+[STYLE],{POSE=¾ gaze lens},{OUTFIT=rust top},{SCENE=studio},{CAM=eye-level MCU};fixed seed+approved face-ref high.NEG:lookalike,younger,blue eyes,long hair,gloss,extra moles,neon.Edit {} only;new face=swap FACE block.
SCENES,locks fixed:1 rain night market,rust coat+cup,teal bokeh.2 library table,open atlas.3 rooftop dusk,wind-blown bob,city lights,arms crossed.
CHECK reject any fail:☐notch/streak/mole/spacing same(drift)?☐bob+centre part?☐key L warm,rim R cool(light)?☐teal/amber/rust only(creep)?☐pores,5 fingers,no plastic skin?
```

## Run

```bash
python3 main.py
# writes /output/entry.txt (999 UTF-8 characters)
MAKEFUN_OUTPUT_DIR=/tmp/formula-out python3 main.py
cat /tmp/formula-out/entry.txt
```

## How it works

`main.py` (Python standard library only) writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`, creating the directory if needed.

## License

MIT — see [LICENSE](LICENSE).
