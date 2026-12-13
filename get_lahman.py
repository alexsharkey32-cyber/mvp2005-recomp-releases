"""Lahman database CSVs into DIR: baseballdatabank on GitHub if it is there, else the CRAN 'Lahman' R package's data."""
import sys, os, subprocess, re, urllib.request, tarfile, io, glob
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
def have(): return os.path.exists(os.path.join(out, 'People.csv')) and os.path.exists(os.path.join(out, 'Batting.csv'))
try:
    subprocess.check_call(['git', 'clone', '-q', '--depth', '1', 'https://github.com/chadwickbureau/baseballdatabank', 'bdb'])
    for f in glob.glob('bdb/core/*.csv') + glob.glob('bdb/contrib/*.csv'): os.replace(f, os.path.join(out, os.path.basename(f)))
    print('lahman: baseballdatabank')
except Exception as e: print('baseballdatabank:', e)
if not have():
    idx = urllib.request.urlopen('https://cran.r-project.org/web/packages/Lahman/index.html').read().decode()
    ver = re.search(r'Version:</td>\s*<td>([^<]+)<', idx).group(1)
    data = urllib.request.urlopen('https://cran.r-project.org/src/contrib/Lahman_%s.tar.gz' % ver).read()
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'rdata', 'pandas'])
    import rdata
    t = tarfile.open(fileobj=io.BytesIO(data))
    for m in t.getmembers():
        if m.name.startswith('Lahman/data/') and m.name.endswith(('.RData', '.rda')):
            raw = t.extractfile(m).read()
            open('/tmp/x.rda', 'wb').write(raw)
            try: conv = rdata.read_rda('/tmp/x.rda')
            except Exception:
                conv = rdata.conversion.convert(rdata.parser.parse_file('/tmp/x.rda'))
            for name, df in conv.items():
                try: df.to_csv(os.path.join(out, name + '.csv'), index=False)
                except Exception as e: print('skip', name, e)
    print('lahman: CRAN Lahman', ver)
print(sorted(os.listdir(out)))
if not have(): sys.exit('no Lahman data')
