"""Audit extracted worlds against a frozen navigation source checkout (offline).

Requires numpy, Pillow and PyYAML. This tool does not run ROS or Gazebo.
"""
from pathlib import Path
from collections import Counter, defaultdict
import csv, json, hashlib, xml.etree.ElementTree as ET, math
import numpy as np
from PIL import Image
import yaml

import argparse, subprocess
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--worlds', type=Path, required=True, help='Extracted worlds directory containing the three scenario directories')
parser.add_argument('--archive', type=Path, required=True, help='Original worlds.zip for its identity hash')
parser.add_argument('--source', type=Path, required=True, help='Navigation repository checkout')
parser.add_argument('--output', type=Path, required=True, help='Output directory')
args=parser.parse_args()
ROOT=args.worlds.resolve()
SRC=args.source.resolve()
GPL=SRC/'Evaluation_GPL'
OUT=args.output.resolve()
OUT.mkdir(parents=True,exist_ok=True)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def parse_sdf(path):
    tree=ET.parse(path); w=tree.getroot().find('world')
    models=[]; problems=[]
    for m in w.findall('model'):
        if m.get('name')=='floor': continue
        po=[float(v) for v in m.findtext('pose','0 0 0 0 0 0').split()]
        is_static=m.findtext('static')=='true'
        if not is_static: problems.append('nonstatic:'+m.get('name'))
        if po[3:] != [0.,0.,0.]: problems.append('rotation:'+m.get('name'))
        for link in m.findall('link'):
            if link.find('pose') is not None: problems.append('linkpose:'+m.get('name'))
            for c in link.findall('collision'):
                if c.find('pose') is not None: problems.append('collisionpose:'+m.get('name'))
                box=c.find('geometry/box/size')
                if box is None:
                    problems.append('nonbox:'+m.get('name')); continue
                size=[float(v) for v in box.text.split()]
                models.append({'name':m.get('name'),'static':is_static,'pose':po,'size':size,
                               'x_bounds':[po[0]-size[0]/2,po[0]+size[0]/2],
                               'y_bounds':[po[1]-size[1]/2,po[1]+size[1]/2]})
    phy=w.find('physics')
    return {'world_name':w.get('name'),'models':models,'unsupported':problems,
            'model_count':len(models),'physics_max_step_s':float(phy.findtext('max_step_size')) if phy is not None else None,
            'declared_real_time_factor':float(phy.findtext('real_time_factor')) if phy is not None else None,
            'plugins':[p.get('name') for p in w.findall('plugin')],
            'floor_size':w.findtext("model[@name='floor']/link/collision/geometry/plane/size")}
def raster(data,shape,origin,res):
    h,w=shape
    x=origin[0]+(np.arange(w)+.5)*res; y=origin[1]+(np.arange(h)+.5)*res
    a=np.full((h,w),254,dtype=np.uint8)
    for m in data['models']:
        a[np.ix_(np.abs(y-m['pose'][1])<=m['size'][1]/2+1e-9,
                 np.abs(x-m['pose'][0])<=m['size'][0]/2+1e-9)]=0
    return a[::-1]
world_rows=list(csv.DictReader((GPL/'worlds.csv').open()))
byworld={r['world']:r for r in world_rows}
route_rows=list(csv.DictReader((GPL/'metrics/routes.csv').open()))
versions={}; allfiles=[]
for d in sorted(p for p in ROOT.iterdir() if p.is_dir()):
    worlds=[]
    for f in sorted(d.glob('*.map.yaml')):
        name=f.name[:-9]; pgm=d/(name+'.pgm'); sdf=d/(name+'.sdf')
        spec=yaml.safe_load(f.read_text()); im=np.array(Image.open(pgm))
        geo=parse_sdf(sdf)
        b=GPL/'inputs'/name.split('_')[0]/name
        hashes={ext:sha(d/(name+ext)) for ext in ('.sdf','.map.yaml','.pgm')}
        match={ext:hashes[ext]==sha(b/(name+ext)) for ext in hashes}
        diff=int(np.count_nonzero(im!=raster(geo,im.shape,spec['origin'],spec['resolution']))) if not geo['unsupported'] else None
        narrowgaps=[]
        if name.startswith('narrow'):
            for i in (0,1):
                low=next(m for m in geo['models'] if m['name']==f'barrier_{i}_lower')
                up=next(m for m in geo['models'] if m['name']==f'barrier_{i}_upper')
                narrowgaps.append({'at_x':low['pose'][0],'y_gap':[low['y_bounds'][1],up['y_bounds'][0]],'width_m':up['y_bounds'][0]-low['y_bounds'][1]})
        worlds.append({'world':name,'family':name.split('_')[0],'declared_split':'validation' if 'validation' in name else 'held_out_test',
                       'sha256':hashes,'matches_stored_GPL':match,'image_width':int(im.shape[1]),'image_height':int(im.shape[0]),
                       'map_yaml':spec,'physical_raster_m':[float(im.shape[1]*spec['resolution']),float(im.shape[0]*spec['resolution'])],
                       'occupied_cells':int(np.count_nonzero(im==0)),'free_cells':int(np.count_nonzero(im==254)),
                       'pixel_values':[int(a) for a in np.unique(im)],'sdf_raster_mismatched_cells':diff,'geometry':geo,'narrow_gaps':narrowgaps})
    groups=defaultdict(list)
    for r in worlds: groups[r['sha256']['.pgm']].append(r['world'])
    versions[d.name]={'world_triplets':len(worlds),'extra_sdf_files':[str(p.relative_to(ROOT)) for p in d.glob('*.sdf') if p.stem not in {r['world'] for r in worlds}],
      'family_counts':dict(Counter(r['family'] for r in worlds)),'split_counts':dict(Counter(r['declared_split'] for r in worlds)),
      'matching_GPL_counts':{ext:sum(r['matches_stored_GPL'][ext] for r in worlds) for ext in ('.sdf','.map.yaml','.pgm')},
      'unique_map_hashes':len(groups),'duplicate_groups':[v for v in groups.values() if len(v)>1],
      'sdf_raster_matching_worlds':sum(r['sdf_raster_mismatched_cells']==0 for r in worlds),'worlds':worlds}

v3=versions['navigation_scenarios_unique_v3']['worlds']
known={r['world']:r for r in v3}
worldhashchecks=[]
for r in world_rows:
    a=known[r['world']]
    worldhashchecks.append({'world':r['world'],'map_hash_match':r['map_sha256']==a['sha256']['.pgm'],
       'sdf_hash_match':r['sdf_sha256']==a['sha256']['.sdf'],'declared_split':r['split'],'same_map_as':r['same_map_as']})
manifest_checks=[]
for kind in ('baseline','expanded_nodes'):
    for r in world_rows:
        f=GPL/'raw'/kind/r['world']/'manifest.json'; m=json.loads(f.read_text())
        d=known[r['world']]
        checks={key:m[key]==r[key] for key in ('world','map_sha256','sdf_sha256')}
        src=GPL/'inputs'/r['world'].split('_')[0]/r['world']
        checks['cases_sha256']=m['cases_sha256']==sha(src/'cases.yaml')
        manifest_checks.append({'source':kind,'world':r['world'],'checks':checks,'state':m.get('state'),'costmap':m.get('costmap'),
                                'runs':m.get('runs'),'warmup':m.get('warmup'),'jobs':m.get('jobs'),'max_odom_distance_m':m.get('max_odom_distance_m'),
                                'clock_start':m.get('clock_start'),'clock_end':m.get('clock_end'),'nodes':m.get('nodes')})
case_checks=[]
for r in world_rows:
    p=GPL/'inputs'/r['world'].split('_')[0]/r['world']/'cases.yaml'; cases=yaml.safe_load(p.read_text())['cases']
    for c in cases:
        matches=[s for s in route_rows if s['world']==r['world'] and s['case']==c['name']]
        yes=len(matches)==1 and all(c[t][i]==float(matches[0][t+'_'+k]) for t in ('start','goal') for i,k in enumerate('xy'))
        case_checks.append({'world':r['world'],'case':c['name'],'route_coords_match':yes,
                            'direct_distance_m':c['direct_distance_m'],'direct_clearance_below_025':c['direct_clearance_below_025']})

summary={
 'source_revision':subprocess.check_output(['git','rev-parse','HEAD'],cwd=SRC,text=True).strip(),'zip_sha256':sha(args.archive),
 'scope':'Static file, geometry and provenance audit; no ROS/Gazebo execution performed.',
 'archive_files':[{'path':str(p.relative_to(ROOT)),'size':p.stat().st_size,'sha256':sha(p)} for p in sorted(ROOT.rglob('*')) if p.is_file()],
 'versions':versions,
 'world_manifest_checks':worldhashchecks,
 'trial_manifest_checks':manifest_checks,
 'route_coordinate_checks':case_checks,
 'gpl_route_split_counts':dict(Counter(r['split'] for r in route_rows)),
 'gpl_route_family_split_counts':dict(Counter(r['split']+':'+r['family'] for r in route_rows)),
 'gpl_effective_world_split_counts':{s:len({r['world'] for r in route_rows if r['split']==s}) for s in {r['split'] for r in route_rows}},
 'extra_candidate_geometry_matches_original':parse_sdf(ROOT/'navigation_scenarios_unique_v3/open_validation_00_physics2ms_candidate.sdf')['models']==parse_sdf(ROOT/'navigation_scenarios_unique_v3/open_validation_00.sdf')['models'],
 'source_direct_world_matches':[{ 'path':str(p.relative_to(ROOT)), 'source_path':str((SRC/'src/robot_aplus_simulation/worlds'/p.name).relative_to(SRC)),
   'source_exists':(SRC/'src/robot_aplus_simulation/worlds'/p.name).is_file(),
   'sha_match':sha(p)==sha(SRC/'src/robot_aplus_simulation/worlds'/p.name) if (SRC/'src/robot_aplus_simulation/worlds'/p.name).is_file() else None } for p in ROOT.glob('*.sdf')]
}
(OUT/'worlds_audit.json').write_text(json.dumps(summary,indent=2))
compact={k:v for k,v in summary.items() if k not in ('archive_files','versions','world_manifest_checks','trial_manifest_checks','route_coordinate_checks')}
compact['versions']={k:{a:b for a,b in v.items() if a!='worlds'} for k,v in versions.items()}
compact['world_hashes_pass']=all(all(c[k] for k in ('map_hash_match','sdf_hash_match')) for c in worldhashchecks)
compact['trial_manifests_pass']=all(all(c['checks'].values()) and c['state']=='complete' for c in manifest_checks)
compact['route_coordinates_pass']=all(c['route_coords_match'] for c in case_checks)
print(json.dumps(compact,indent=2))
