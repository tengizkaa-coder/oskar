#!/usr/bin/env python3
from pathlib import Path
from zipfile import ZipFile
import hashlib, json, os, shutil, tempfile
from datetime import datetime

root = Path('/var/www/azot-msk')
archive = Path('/root/azot-privacy-update.zip')
def sha(data): return hashlib.sha256(data).hexdigest()
with ZipFile(archive) as z:
    manifest = json.loads(z.read('manifest.json'))
    changes=[]
    for entry in manifest:
        rel=Path(entry['path'])
        if rel.is_absolute() or '..' in rel.parts: raise SystemExit('Ошибка пути в архиве')
        target=root / rel
        if target.is_symlink() or not target.is_file() or sha(target.read_bytes()) not in entry['old']:
            raise SystemExit(f'Обновление остановлено: файл изменён или отсутствует: {target}')
        data=z.read('files/'+rel.as_posix())
        if sha(data)!=entry['new']: raise SystemExit(f'Ошибка проверки архива: {rel}')
        changes.append((rel,target,data))
    backup=Path('/root')/('azot-privacy-backup-'+datetime.now().strftime('%Y%m%d-%H%M%S'))
    backup.mkdir(mode=0o700)
    for rel,target,data in changes:
        dest=backup/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(target,dest)
    try:
        for rel,target,data in changes:
            fd,tmp=tempfile.mkstemp(prefix='.update-',dir=target.parent)
            try:
                with os.fdopen(fd,'wb') as f: f.write(data)
                os.chmod(tmp,target.stat().st_mode & 0o777)
                os.replace(tmp,target)
            finally:
                if os.path.exists(tmp):os.unlink(tmp)
    except Exception:
        for rel,target,data in changes:shutil.copy2(backup/rel,target)
        raise
    print(f'Готово. Обновлено файлов: {len(changes)}. Резервная копия: {backup}')
