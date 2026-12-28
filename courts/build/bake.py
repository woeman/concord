"""From a court's two renders to the files the game loads, through Agora's own bake (Agora/blender/saga-film/bake.py).

    AGORA=../../../Agora python3 bake.py <hegra|birkleyn|susa|ur|ur-deep> <desk.exr> <phone.exr>

The pictures go to courts/saga/film. The colour of each place is in GRADE below.
"""
import os, sys
sys.path.insert(0, os.path.join(os.environ.get('AGORA', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../Agora')), 'blender/saga-film'))
import stage_cams, importlib.util
CAMERA = {'hegra': 'buried-treasury', 'birkleyn': 'drowned-shrine', 'susa': 'sun-court'}      # each court is seen through the camera Agora already has for that match
GRADE = {
    'hegra': {'exposure': .98, 'warm': [1.02, 1, .96], 'sat': 1.06, 'contrast': 1.10, 'start': 26, 'density': .010, 'haze': [.66, .66, .67], 'melt': True, 'sky': {'zenith': [.07, .22, .58], 'clouds': .25}},
    'birkleyn': {'exposure': 1.12, 'warm': [1.01, 1, 1.0], 'sat': 1.06, 'contrast': 1.05, 'start': 34, 'density': .010, 'haze': [.74, .82, .92]},
    'susa': {'exposure': 1.04, 'warm': [1.01, 1, .985], 'sat': 1.10, 'contrast': 1.08, 'start': 38, 'density': .0055, 'far': .84, 'haze': [.66, .75, .82], 'melt': True, 'sky': {'zenith': [.10, .28, .62], 'clouds': .25}},
    'ur': {'exposure': 1.14, 'warm': [1, 1, 1.02], 'sat': 1.10, 'contrast': 1.08, 'start': 40, 'density': .006, 'far': .86, 'haze': [.70, .50, .55], 'melt': True, 'sky': {'zenith': [.12, .19, .52], 'clouds': .25, 'moon': {'desk': [23.5, 1.0, 1.25, 1.7], 'phone': [14.5, 3.8, 1.35, 1.7]}}},
    'ur-deep': {'exposure': .50, 'warm': [.98, 1, 1.03], 'sat': 1.12, 'contrast': 1.12, 'start': 15, 'density': .034, 'far': .985, 'haze': [.012, .120, .160], 'bloom': .10, 'threshold': .9, 'melt': True, 'sky': {'zenith': [.03, .27, .33], 'clouds': 0}},
}
for court, camera in CAMERA.items(): stage_cams.CAMERAS[court] = stage_cams.CAMERAS[camera]
stage_cams.CAMERAS['ur'] = stage_cams.CAMERAS['ur-deep'] = {'desk': ((0, 2.35, -2.1), .405, 18.3, 1.04, .47), 'phone': ((0, 1.9, -2.6), .49, 18.7, .556, .741)}      # Agora films no picture for the first match, so this one is ours (ur.py)

if __name__ == '__main__':
    path = os.path.join(os.environ.get('AGORA', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../Agora')), 'blender/saga-film/bake.py')
    spec = importlib.util.spec_from_file_location('agora_bake', path); agora = importlib.util.module_from_spec(spec); spec.loader.exec_module(agora)
    agora.main(sys.argv[1], sys.argv[2], sys.argv[3], os.path.join(os.path.dirname(os.path.abspath(__file__)), '../saga/film'), GRADE[sys.argv[1]])
