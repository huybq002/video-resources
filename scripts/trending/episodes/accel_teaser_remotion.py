"""30-40 s curiosity-gap Shorts teaser for the accelerating-universe video (scene set 'accel-teaser')."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import frame_dragging_remotion as base
import accel_remotion as ar
VI=dict(ar.VI,ouTitle='là thứ ta chưa gọi được tên',ouSub='Xem video đầy đủ để biết cách ta phát hiện ra')
EN=dict(ar.EN,ouTitle='is something we cannot yet name',ouSub='Watch the full video to see how we found it')
TR=[{'kind':'slide-left','frames':10,'reason':'Hard push from the surprise to the measurement.'},
    {'kind':'wipe','frames':10,'reason':'From the faint stars to the farther distance.'},
    {'kind':'slide-up','frames':10,'reason':'From the distance to the unknown ingredient.'},
    {'kind':'fade','frames':14,'reason':'To the cliffhanger close.'}]
base.CFG.update(labels={'vi':VI,'en':EN},trans=TR,sceneSet='accel-teaser')
render=base.render;still=base.still;build=base.build
