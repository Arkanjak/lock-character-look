from pathlib import Path

TEXT = """LOCK LOOK
1 ANCHOR verbatim: Mira,9,round face,amber eyes,freckles,black bob,red bow,mustard hoodie #E8A317,teal shorts #0E7C7B,white sneakers,4-head proportions.
2 SHEET: front/side/back, expressions neutral/joy/sad/shock/angry/blink, 6 poses; hero+sheet refs every shot, weight .85.
3 SHOT: [anchor]+[one action]+[CU/MS/WS,35mm,push-in]+[soft warm light]+[flat 2D anime,clean lines]. Neg: extra fingers,face morph,outfit change,duplicate,text,watermark.
4 LOCK: seed42 fixed(+1 regen), LoRA/adapter if any, same wardrobe/props/bg plate, one change/shot, last-frame=next first-frame.
5 AUDIO FIRST: locked cloned voice ID, bright girl, slight lisp, 2.2 words/s, .3s pauses; lip-sync to audio, check p/b/m; ambience -28dB, SFX/music on beats, -14 LUFS.
6 QC: 2x upscale, 24fps interpolation, deflicker. Drift:raise ref, lower motion. Outfit:restate anchor+neg. Voice:same ID. Flicker:deflicker/seed+1. Artifacts:inpaint. Check eyes/hands at 200%. Export 1080x1920 24fps H.264 12Mbps."""


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
