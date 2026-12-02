"""Silent cross-topic visual checks using the same rig and shared places as production."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import worlds as W

out = pathlib.Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
film = dict(style="B2", fps=24, size=[1920,1080], duration=12,
            cast={"hero":dict(shirt="#d65b48",bottom="shorts",bottomColor="#334a70",hair="#4a3024"),
                  "partner":dict(shirt="#508d86",bottom="skirt",bottomColor="#6a4b88",hairStyle="long",hair="#382e27",sandals=True)},
            places={"money":W.room(), "mystery":W.gate_night(), "relationships":W.courtyard(),
                    "psychology":dict(sky={"top":"#e8e6dd","bottom":"#f5f1e6"},
                                      far=[dict(type="ground",y=900,color="#ded9cd")],
                                      visual_mode="minimal",visual_reason="An abstract decision with two people alone on a stage")},
            scenes=[], shots=[], captions=[], cards=[], words=[], events=[], models={}, theme=dict(size=44))
for i,(place,verbs) in enumerate([("money",("point","look")),("mystery",("walk","run")),
                                 ("relationships",("give","take")),("psychology",("wave","crossArms"))]):
    start=i*3
    scene=dict(id=place,place=place,t0=start,t1=start+3,cast={
        "hero":dict(x=750,y=930,s=.9,facing=1),"partner":dict(x=1190,y=930,s=1.05,facing=-1)},
        actions=[],props=[],spills=[],hangers=[],ambient=[],particles=[])
    for who,verb in zip(scene["cast"],verbs):
        action=dict(who=who,verb=verb,t0=start+.1,t1=start+2.9)
        if verb in ("walk","run"):
            action["to"]=[870 if who=="hero" else 1070,930]
        scene["actions"].append(action)
    film["scenes"].append(scene)
    film["shots"].append(dict(scene=place,t0=start,t1=start+3,kind="two",cam=dict(z=[1.8,1.8],c=[[980,745]])))
    if place=="relationships":
        scene["cast"]["hero"]["x"]=870;scene["cast"]["partner"]["x"]=1080
        scene["props"]=[dict(id="bag",prop="bag",x=975,y=800,s=.48,held=[
            dict(who="hero",t0=6,t1=7.5),dict(who="partner",t0=7.5,t1=9)])]
        scene["transfers"]=[dict(prop="bag",**{"from":"hero"},to="partner",t0=6.2,contact=7.5,t1=8.7,point=[975,710])]
        scene["attention"]=[dict(who=who,target="bag",t0=6.1,t1=8.8) for who in scene["cast"]]
        film["shots"][-1]["t1"]=7.9
        film["shots"] += [dict(scene=place,t0=7.9,t1=8.5,kind="close",hide=["partner"],cam=dict(z=[3,3],c=[[870,700]])),
                          dict(scene=place,t0=8.5,t1=9,kind="two",cam=dict(z=[1.8,1.8],c=[[980,745]]))]
(out/"film.json").write_text(json.dumps(film,indent=1),encoding="utf-8")
print(out/"film.json")
