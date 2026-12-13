"""Assemble le site personnel existant et le laboratoire sans modifier les sources."""
from pathlib import Path
import os,subprocess,shutil
PROJECT=Path(__file__).resolve().parents[1]
REPO=Path(os.environ['GITHUB_WORKSPACE']).resolve()
DEST=REPO/'_site';DEST.mkdir(exist_ok=True)
tracked=subprocess.check_output(['git','ls-files','-z'],cwd=REPO).decode().split('\0')
for name in tracked:
 if not name or name.startswith(('.github/','projects/data-science-lab/','data-science-lab/','_site/')):continue
 source=REPO/name
 if source.is_file():
  target=DEST/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,target)
shutil.copytree(PROJECT/'out',DEST/'data-science-lab',dirs_exist_ok=True)
assert (DEST/'index.html').is_file(), 'La page personnelle doit être préservée.'
assert (DEST/'data-science-lab/index.html').is_file()
print('Page personnelle conservée ; Data Science Lab ajouté sous /data-science-lab/.')
