from pathlib import Path
import argparse
import json
import xml.etree.ElementTree as ET

from svgpathtools import parse_path

parser = argparse.ArgumentParser()
parser.add_argument('root', type=Path)
args = parser.parse_args()
root = args.root
count = 0
for file in sorted((root/'images'/'emblems').glob('*.svg')):
    entry = ET.parse(file).getroot()
    paths = entry.findall('{http://www.w3.org/2000/svg}path')
    if not paths:
        raise ValueError(f'Missing graphic in {file.name}')
    for element in paths:
        path = parse_path(element.attrib['d'])
        if not path or path.length() <= 0:
            raise ValueError(f'Empty graphic in {file.name}')
        x0, x1, y0, y1 = path.bbox()
        if not (0 <= x0 <= x1 <= 24 and 0 <= y0 <= y1 <= 24):
            raise ValueError(f'Graphic outside viewBox in {file.name}: {(x0,x1,y0,y1)}')
    count += 1
print(json.dumps({'parsed_nonempty_paths_within_24px_viewbox':count}))
