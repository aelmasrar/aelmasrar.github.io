"""Installe Gitleaks dans le projet et vérifie l'archive avec les SHA-256 officielles."""
from pathlib import Path
from urllib.request import urlopen
import platform,tarfile,hashlib,io
ROOT=Path(__file__).resolve().parents[1];DEST=ROOT/'.local-tools';DEST.mkdir(exist_ok=True)
VERSION='8.30.1'
system={'Darwin':'darwin','Linux':'linux'}[platform.system()]
arch='arm64' if platform.machine() in ['arm64','aarch64'] else 'x64'
filename=f'gitleaks_{VERSION}_{system}_{arch}.tar.gz';base=f'https://github.com/gitleaks/gitleaks/releases/download/v{VERSION}/'
with urlopen(base+f'gitleaks_{VERSION}_checksums.txt',timeout=60) as response:checksums=response.read().decode()
with urlopen(base+filename,timeout=60) as response:archive=response.read()
expected=next(line.split()[0] for line in checksums.splitlines() if line.endswith(filename))
if hashlib.sha256(archive).hexdigest()!=expected:raise SystemExit('Empreinte Gitleaks invalide')
with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
 member=tar.extractfile('gitleaks');assert member is not None
 (DEST/'gitleaks').write_bytes(member.read())
(DEST/'gitleaks').chmod(0o755)
print(f'Gitleaks {VERSION} vérifié et installé localement.')
