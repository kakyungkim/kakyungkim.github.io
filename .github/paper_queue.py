from datetime import datetime,timezone,timedelta,date
from pathlib import Path
from hashlib import sha256
import html,re,os,gzip,base64

HASHES = {
    "2026-W47": "43f607bf6b7f0aded8275419fc1d2eca8e9dc78d419cd54cb9299dff3ea2e0a1",
    "2026-W48": "e618bafecb7cb18700737835ebed078584c1896f5e581f5d9926f498012c0e74",
    "2026-W49": "57b1739ed7855ee4546d1605f23453a54a77c15c6c066baaeb9e54e0a0b833ad",
    "2026-W50": "21735d619625e042cf983c4a1f26fc1290aa6fc480873a7ead02bb84e3392e5e"
}

def due(day):
    if day.year!=2026 or day.month!=12 or not 16<=day.day<=19:
        return None
    return f'2026-W{day.day+31}'

def release(day,root,env):
    week=due(day)
    if not week:
        return
    target=root/(week+'.html')
    idx=root/'index.html'
    index=idx.read_text()
    if target.exists():
        if week+'.html' not in index or sha256(target.read_bytes()).hexdigest()!=HASHES[week]:
            raise ValueError('Conflicting release')
        return
    if week+'.html' in index:
        raise ValueError('Unexpected existing entry')
    data=gzip.decompress(base64.b64decode(env['PAPER_'+week.replace('-','_')],validate=True))
    if sha256(data).hexdigest()!=HASHES[week]:
        raise ValueError('Wrong edition')
    title=re.search(r'<h1>([^<]+)</h1>',data.decode())[1]
    marker='<!-- ENTRIES:INSERT_AFTER -->'
    if index.count(marker)!=1:
        raise ValueError('Missing archive marker')
    entry=f'<a href="{week}.html" class="block bg-white border border-gray-200 rounded-xl p-5 hover:border-indigo-400"><p class="text-xs text-gray-400 mb-1">{week}</p><p class="font-bold text-gray-900">{html.escape(html.unescape(title))}</p></a>'
    target.write_bytes(data)
    idx.write_text(index.replace(marker,marker+chr(10)+'        '+entry))
    return week

if __name__=='__main__':
    day=datetime.now(timezone(timedelta(hours=9))).date()
    print(release(day,Path('paper-radar'),os.environ) or '')
