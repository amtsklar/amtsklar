"""Fügt Kapitel zusammen, nummeriert Kapitel 1-14 (US: 1-15), ergänzt Impressum und Anmerkungen."""
import sys, glob, re, subprocess
L=sys.argv[1]
def cfg(k): return subprocess.check_output(['bash','-c',f'source ./config.sh; printf %s "${k}"'],text=True)
n,a,m=cfg('IMPRESSUM_NAME'),cfg('IMPRESSUM_ADRESSE'),cfg('IMPRESSUM_MAIL'); aut=cfg('AUTOR')
import os
TEST=os.environ.get('TEST')
if TEST and L=='de':
    print(f'''# Leseexemplar {{.unlisted}}

**Alle Arschlöcher wieder** von {aut}

Das ist eine Testfassung für ausgewählte Leserinnen und Leser. Bitte nicht weitergeben und nicht online stellen.

Lies es, wie du ein gekauftes Buch lesen würdest. Wo du aufhörst oder blätterst, mach dir ein Zeichen. Genau das wollen wir wissen. Die Fragen stehen ganz hinten.

Text, Karikaturen und Covergestaltung wurden mit Unterstützung von KI (Claude von Anthropic) erstellt. Szenen und Personen sind erfunden, bis auf die Quiche und das, was der Autor sonst von sich erzählt. Das ist passiert, zum Teil verfremdet.
''')
elif TEST:
    print(f'''# Review Copy {{.unlisted}}

**Home for the Assholes** by {aut}

This is a test version for a small group of readers. Please don't share it or post it online.

Read it the way you'd read a book you bought. Wherever you stop or start skipping, make a note. That's exactly what we want to know. The questions are at the very end.

Text, cartoons, and cover design were created with the help of AI (Claude by Anthropic). Scenes and characters are fictional, except for the quiche story and the other things the author tells about himself. Those things happened, though some details have been changed.
''')
elif L=='de':
    print(f'''# Impressum {{.unlisted}}

**Alle Arschlöcher wieder**\\
Schwierige Verwandte zähmen leicht gemacht

© 2026 {aut}. Alle Rechte vorbehalten.

Medieninhaber, Herausgeber und Hersteller:\\
{n}, {a}\\
Registriert in der Republik Zypern, Registernummer HE 461536\\
Verlags- und Herstellungsort: Paphos\\
Kontakt: {m}

Text, Karikaturen und Covergestaltung wurden mit Unterstützung von KI (Claude von Anthropic) erstellt.

Szenen und Personen sind erfunden, bis auf die Quiche und das, was der Autor sonst von sich erzählt. Das ist passiert, zum Teil verfremdet. Ähnlichkeiten mit deinem Schwager sind zufällig.
''')
else:
    print(f'''# Copyright {{.unlisted}}

**Home for the Assholes**\\
How to Tame Difficult Relatives, Survive Every Holiday, and Still Get Dessert

© 2026 {aut}. All rights reserved.

Published by {n}\\
{a}\\
Registered in the Republic of Cyprus, registration number HE 461536\\
Contact: {m}

Text, cartoons, and cover design were created with the help of AI (Claude by Anthropic).

Scenes and characters are fictional, except for the quiche story and the other things the author tells about himself. Those things happened, though some details have been changed. Any resemblance to your brother-in-law is a coincidence.
''')
for f in sorted(glob.glob(f'{L}/*.md')):
    s=open(f).read().replace('{L}',L); k=int(re.search(r'/(\d+)',f)[1])
    if 1<=k<=15: s=re.sub(r'^# ',f'# {k}. ',s,count=1)
    if k==16 and TEST:
        i=s.index('\n[^'); s=s[:i]+'\n\n'+open(f'testfragen-{L}.md').read()+s[i:]
    if k==16:
        i=s.index('\n[^'); s=s[:i]+'\n'+s[i:]+('\n\n# Anmerkungen\n' if L=='de' else '\n\n# Notes\n')
    print(s+'\n')
