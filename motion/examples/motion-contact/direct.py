"""Silent continuous walk/run, chair entry/exit and mattress-contact review."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import worlds as W

out = pathlib.Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
film = dict(style="B2", fps=24, size=[1920,1080], duration=24,
            cast={"hero":dict(shirt="#d65b48",bottom="shorts",bottomColor="#334a70",hair="#4a3024"),
                  "partner":dict(shirt="#508d86",bottom="skirt",bottomColor="#6a4b88",hairStyle="long",hair="#382e27",sandals=True)},
            places={},
            scenes=[], shots=[], captions=[], cards=[], words=[], events=[], models={}, theme=dict(size=44))

# Two lanes keep silhouettes separate; both directions/scales use the production rig.
film["places"]={"walk":W.courtyard(),"run":W.street(modern=True),"sit":W.room(),"lie":W.room()}
for i,verb in enumerate(["walk","run","sit","lie"]):
    start=i*5
    scene=dict(id=verb,place=verb,t0=start,t1=start+(9 if verb=="lie" else 5),cast={
        "hero":dict(x=560,y=930,s=1,facing=1),
        "partner":dict(x=1360,y=930,s=.9,facing=-1)},actions=[],props=[],spills=[],hangers=[],ambient=[],particles=[])
    place=film["places"][verb]
    for who,c in scene["cast"].items():
        action=dict(who=who,verb=verb,t0=start+.5,t1=start+3.6)
        if verb in ("walk","run"):
            action["to"]=[c["x"]+c["facing"]*(240 if verb=="walk" else 350),930]
        else:
            kind="seat" if verb=="sit" else "bed"
            y=930-56.5*c["s"] if verb=="sit" else 930-65*c["s"]
            w=100*c["s"] if verb=="sit" else 470*c["s"]
            anchor=W.add_support(place,who,kind=kind,x=c["x"],y=y,w=w,floor=930,facing=c["facing"])
            action["support"]=anchor
            if verb=="lie":action.update(t0=start+.5,t1=start+5.5) # sit, recline, hold, rise, stand
        scene["actions"].append(action)
    film["scenes"].append(scene)
    film["shots"].append(dict(scene=verb,t0=start,t1=scene["t1"],kind="wide",cam=dict(z=[1.35,1.35],c=[[960,735]])))
(out/"film.json").write_text(json.dumps(film,indent=1),encoding="utf-8")
print(out/"film.json")
