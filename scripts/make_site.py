"""Copy the claude.ai artifact version of the game into the website folder, swapping claude.ai-only text."""
import sys, shutil, os
src, dst = sys.argv[1], sys.argv[2]   # e.g. ../ball-knowledge  .
s = open(os.path.join(src, 'index.html'), encoding='utf-8').read()
for a, b in [('<script>\n{', '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>\n<script src="config.js"></script>\n<script src="account.js"></script>\n<script>\n{'),
             ('</nav></header>', '</nav><span id="acct"></span></header>'),
             ("$('mpmsg').textContent='Multiplayer needs you signed in on claude.ai with access to this game.'", "$('mpmsg').textContent='Online multiplayer is coming soon.'"),
             ("const SHARE_URL = 'https://claude.ai/artifact/9iJyH5UrwG1aUEiWGdj2Pp';", "const SHARE_URL = /claude\\.ai|claudeusercontent/.test(location.host) ? 'https://claude.ai/artifact/9iJyH5UrwG1aUEiWGdj2Pp' : location.origin + '/';")]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(s)
for f in os.listdir(os.path.join(src, 'data')): shutil.copy(os.path.join(src, 'data', f), os.path.join(dst, 'data', f))
print('ok')
