"""From a court's two renders to the files the game loads, through Agora's own bake (Agora/blender/saga-film/bake.py).

    AGORA=../../../Agora python3 bake.py <hegra|birkleyn|susa> <desk.exr> <phone.exr>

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
}
for court, camera in CAMERA.items(): stage_cams.CAMERAS[court] = stage_cams.CAMERAS[camera]

if __name__ == '__main__':
    path = os.path.join(os.environ.get('AGORA', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../Agora')), 'blender/saga-film/bake.py')
    spec = importlib.util.spec_from_file_location('agora_bake', path); agora = importlib.util.module_from_spec(spec); spec.loader.exec_module(agora)
    agora.main(sys.argv[1], sys.argv[2], sys.argv[3], os.path.join(os.path.dirname(os.path.abspath(__file__)), '../saga/film'), GRADE[sys.argv[1]])
