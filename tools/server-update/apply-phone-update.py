#!/usr/bin/env python3
"""Safely apply the phone visibility update to the installed site."""
from pathlib import Path
from zipfile import ZipFile
import datetime, hashlib, json, os, shutil, sys, tempfile

ARCHIVE = Path('/root/alcohub-phone-update.zip')
SOURCE = Path('/opt/alcohub')
WEB = Path('/var/www/alcohub')

def digest(data): return hashlib.sha256(data).hexdigest()

with ZipFile(ARCHIVE) as z:
    manifest = json.loads(z.read('manifest.json'))
    changes = []
    for entry in manifest['files']:
        rel = Path(entry['path'])
        if rel.is_absolute() or '..' in rel.parts:
            raise SystemExit('Недопустимый путь в архиве')
        data = z.read('files/' + rel.as_posix())
        if digest(data) != entry['new_sha256']:
            raise SystemExit(f'Ошибка проверки архива: {rel}')
        roots = [SOURCE] if rel.parts[0] == 'tools' else [SOURCE, WEB]
        for root in roots:
            path = root / rel
            if not path.is_file() or path.is_symlink() or digest(path.read_bytes()) != entry['old_sha256']:
                raise SystemExit(f'Файл изменён или отсутствует: {path}. Обновление не применено; нужна проверка вручную.')
            changes.append((root,path,rel,data))
    backup = Path('/root') / ('alcohub-phone-backup-' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    backup.mkdir(mode=0o700)
    for root,path,rel,data in changes:
        dst = backup / ('source' if root == SOURCE else 'web') / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dst)
    try:
        for root,path,rel,data in changes:
            fd,tmp = tempfile.mkstemp(prefix='.update-',dir=path.parent)
            try:
                with os.fdopen(fd,'wb') as f: f.write(data)
                os.chmod(tmp, path.stat().st_mode & 0o777)
                os.replace(tmp,path)
            finally:
                if os.path.exists(tmp): os.unlink(tmp)
    except Exception:
        for root,path,rel,data in changes:
            src = backup / ('source' if root == SOURCE else 'web') / rel
            shutil.copy2(src,path)
        raise
    print(f'Готово. Обновлено файлов: {len(changes)}. Резервная копия: {backup}')
