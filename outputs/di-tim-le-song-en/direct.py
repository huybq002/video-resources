import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "motion"))
from topics import run
run("di-tim-le-song-en", pathlib.Path(__file__).parent)
