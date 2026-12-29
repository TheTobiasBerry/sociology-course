"""Unlock the course locally with Python 3 and GnuPG."""
from pathlib import Path
import getpass, hashlib, os, subprocess, sys, tempfile, zipfile

root = Path(__file__).resolve().parent
source = root / 'Sociology_Claude_Handoff.zip.gpg'
dest = root / 'private' / 'course'
if dest.exists():
    sys.exit('private/course exists. Keep your existing work and run its tools/check.py.')
if hashlib.sha256(source.read_bytes()).hexdigest() != '9a0d24df7285c6c641bebf6ae80f8f034058c88276a51e4c8ecaa2e897b0c060':
    sys.exit('Archive checksum mismatch. Retrieve a clean copy.')
os.umask(0o077)
dest.parent.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
    package = Path(temp) / 'handoff.zip'
    key = getpass.getpass('Course passphrase: ')
    subprocess.run(['gpg','--batch','--pinentry-mode','loopback','--no-symkey-cache',
                    '--passphrase-fd','0','--output',str(package),'--decrypt',str(source)],
                   input=(key+'\n').encode(),check=True)
    target = Path(temp) / 'course'
    with zipfile.ZipFile(package) as z:
        if len(z.namelist()) != 33 or z.testzip():
            sys.exit('Unexpected archive contents.')
        z.extractall(target)
    subprocess.run([sys.executable,'tools/check.py'],cwd=target,check=True)
    target.rename(dest)
print('Ready. Open private/course/START_HERE.md')
