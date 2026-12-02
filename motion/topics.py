"""Per-topic staging for auto_direct (looks, places, who is on stage in each scene). Used by outputs/<id>/direct.py."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import worlds as W
from auto_direct import direct

TOPICS = {
    "art-of-war": dict(
        looks={"mara": dict(shirt="#c4544a", bottom="shorts", bottomColor="#5a3f28", hair="#2d2a26", hairStyle="long", shoes="#4a3a2e"),
               "tavo": dict(shirt="#6f8f5a", robe=True, hairStyle="bald", moustache=True, shoes="#5a3f28")},
        places=lambda: [P for _ in range(4) for P in [("hill", W.farm("morning")), ("camp-dusk", W.farm("dusk")), ("field", W.wheat("day", gusts=[])), ("sunrise", W.farm("day"))]][:13],
        on_stage=[["mara", "tavo"]] * 13),
    "di-tim-le-song": dict(
        looks={"reader": dict(shirt="#8d8d8d", bottom="skirt", bottomColor="#4a4a4a", hairStyle="short", hair="#2d2a26")},
        places=lambda: [("gate", W.gate("dusk")), ("study", W.room("day", wall="#efe8d8", floor="#c9b79a", accent="#9aa7a0")), ("gate-night", W.gate_night()),
                        ("grey-road", W.road("overcast")), ("yard", W.courtyard("dusk")), ("night-room", W.room("night", wall="#2e3350", floor="#5a4a3e", accent="#3f4a66")),
                        ("wheat-sunset", W.wheat("sunset", gusts=[])), ("meadow", W.farm("morning")), ("study2", W.room("day", wall="#e6efe9", floor="#bfae95", accent="#7aa396")),
                        ("modern-street", W.street("day", modern=True)), ("night-room2", W.room("night", wall="#33283a", floor="#5a463e", accent="#5a3f5a")),
                        ("yard2", W.courtyard("day")), ("clinic", W.room("day", wall="#dfe9e6", floor="#b9c4c0", accent="#7ea39b")),
                        ("farm-sunrise", W.farm("morning")), ("grey-room", W.room("overcast", wall="#c9ccd1", floor="#9a9488", accent="#7a8290")),
                        ("wheat-end", W.wheat("sunset", gusts=[]))],
        on_stage=[["reader"]] * 16),
    "the-hum": dict(
        looks={"dana": dict(shirt="#e0b04a", bottom="skirt", bottomColor="#6a4b88", hairStyle="curly", hair="#4a3024"),
               "omar": dict(shirt="#4f86c6", bottom="shorts", bottomColor="#334a70", hair="#2d2a26"),
               "lin": dict(shirt="#f4f4f0", bottom="skirt", bottomColor="#7ea39b", hairStyle="long", hair="#2d2a26")},
        places=lambda: [("kitchen", W.room("night", wall="#3a4059", floor="#6b5a4a", accent="#4a5a70")),
                        ("street", W.street("night", modern=True)),
                        ("clinic", W.room("day", wall="#dfe9e6", floor="#b9c4c0", accent="#7ea39b")),
                        ("kitchen", W.room("night", wall="#3a4059", floor="#6b5a4a", accent="#4a5a70"))],
        on_stage=[["dana", "omar"], ["dana", "omar"], ["dana", "lin"], ["dana", "omar"]]),
}


def run(film_id, here):
    topic, lang = film_id.rsplit("-", 1); root = HERE.parent
    cfg = TOPICS[topic]
    story = root / "stories" / ("vi" if lang == "vi" else "") / f"{film_id}.json"
    places = cfg["places"]()
    uniq = {}
    for n, w in places: uniq.setdefault(n, w)
    return direct(story, root / "outputs" / film_id / "voice", root / "outputs" / film_id / "landscape", cfg["looks"], places, cfg["on_stage"])
