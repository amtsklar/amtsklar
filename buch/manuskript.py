"""Fügt Kapitel zusammen, nummeriert Kapitel 1-15, ergänzt Impressum und Anmerkungen."""
import sys, glob, re, subprocess
L=sys.argv[1]
def cfg(k): return subprocess.check_output(['bash','-c',f'source ./config.sh; printf %s "${k}"'],text=True)
n,a,m=cfg('IMPRESSUM_NAME'),cfg('IMPRESSUM_ADRESSE'),cfg('IMPRESSUM_MAIL'); aut=cfg('AUTOR')
if L=='de':
    print(f'''# Impressum {{.unlisted}}

**Alle Arschlöcher wieder**\\
Schwierige Verwandte zähmen leicht gemacht

© 2026 {aut}. Alle Rechte vorbehalten.

Medieninhaber, Herausgeber und Hersteller: {n}, {a}\\
Verlags- und Herstellungsort: siehe Anschrift\\
Kontakt: {m}

Text, Übersetzung, Karikaturen und Covergestaltung wurden mit Unterstützung von KI (Claude von Anthropic) erstellt.

Alle Szenen und Personen sind erfunden. Ähnlichkeiten mit deinem Schwager sind zufällig.
''')
else:
    print(f'''# Copyright {{.unlisted}}

**Home for the Assholes**\\
How to Tame Difficult Relatives, Survive Every Holiday, and Still Get Dessert

© 2026 {aut}. All rights reserved.

Published by {n}, {a}\\
Contact: {m}

Text, translation, cartoons, and cover design were created with the help of AI (Claude by Anthropic).

All scenes and characters are fictional. Any resemblance to your brother-in-law is a coincidence.
''')
for f in sorted(glob.glob(f'{L}/*.md')):
    s=open(f).read().replace('{L}',L); k=int(re.search(r'/(\d+)',f)[1])
    if 1<=k<=15: s=re.sub(r'^# ',f'# {k}. ',s,count=1)
    if k==16:
        i=s.index('\n[^'); s=s[:i]+'\n'+s[i:]+('\n\n# Anmerkungen\n' if L=='de' else '\n\n# Notes\n')
    print(s+'\n')
