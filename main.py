import os

TEXT = """MARA VOSS,34
FACE(never edit):long-oval,jaw=.72\u00d7cheekbones,high flat cheeks,pointed chin;almond eyes,1-eye gap,L hazel-green/R brown;straight brows,4mm crescent scar,R brow-tail;straight nose;full lower/thin upper lip,L dimple;2mm mole under L eye;olive porous skin,nose freckles;black centre-part,widow's peak,collarbone hair.
STYLE/LIGHT:editorial photo,shallow DOF;teal shadows/amber/rust;soft key cam-L 45\u00b03200K,rim cam-R 5600K,low contrast,lifted blacks,35mm grain.
FORMULA:[FACE]+[POSE=\u00be,chin level]+[OUTFIT=rust coat]+[SCENE=studio]+[CAMERA=85mm eye-level]+[STYLE/LIGHT];neg:lookalike,matched irises,plastic skin,6 fingers,moved mole/hairline;seed fixed,face.85/style.6;vary[]only;swap FACE=new character.
SCENES:1 rain tram,rust coat,over-shoulder:scar/mole/iris-pair.2 night kitchen,white shirt,laughing:L key,freckles/pores.3 desert dawn,denim:widow's peak/dimple.
CHECK(fail=reroll):scar+mole+heterochromia?eye-gap/brow/nose/jaw same?key-L warm/cool?no palette-creep?5 fingers,real skin?
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
