"""Reproducible regional land reference from cached Natural Earth110m PD data."""
from pathlib import Path
import json
from PIL import Image,ImageDraw
r=Path(__file__).resolve().parents[4]/'outputs/year-without-summer/research'
def render():
 im=Image.new('RGB',(1000,650),'#465562');d=ImageDraw.Draw(im)
 for f in json.loads((r/'natural-earth-land.geojson').read_text())['features']:
  g=f['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  for rings in polys:
   for j,ring in enumerate(rings):
    pts=[((lon+110)*1000/150,(80-lat)*650/80) for lon,lat in ring]
    d.polygon(pts,fill='#a2a48a' if not j else '#465562')
 return im
if __name__=='__main__':render().save(r/'atlantic-reference-reproduction.png')
