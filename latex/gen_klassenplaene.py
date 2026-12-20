vb=[("9:50","6a-5a","6b-6c"),("9:58","5b-5c","6a-6d"),("10:06","6b-5a","6c-6d"),("10:14","6a-5b","6c-5c"),
("10:22","5a-5c","6b-6d"),("10:30","6d-5b","6a-6c"),("10:38","6b-5c","6d-5a"),("10:46","6c-5b","6a-6b"),
("10:54","5a-5b","6d-5c"),("11:02","6a-5c","6b-5b"),("11:10",None,"6c-5a")]
fs=[("8:15","J",1,2),("8:21","M",1,2),("8:27","J",3,4),("8:33","M",3,4),("8:39","J",1,3),("8:45","M",1,3),
("8:51","J",2,4),("8:57","M",2,4),("9:03","J",1,4),("9:09","M",1,4),("9:15","J",2,3),("9:21","M",2,3)]
f5=[("8:15","5a","5b"),("8:35","5a","5c"),("8:55","5b","5c")]
def vbgames(c):
    out=[]
    for i,(t,a,b) in enumerate(vb,1):
        for field,g in (("Feld Jg. 5",a),("Feld Jg. 6",b)):
            if g and c in g.split("-"):
                o=[x for x in g.split("-") if x!=c][0]
                out.append((i,t,field,o))
    return out
H=r"""\documentclass[a4paper,12pt]{article}
\usepackage[margin=1.8cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,xcolor,colortbl,array}
\pagestyle{empty}\setlength{\parindent}{0pt}
\definecolor{fbl}{HTML}{C8E6C9}\definecolor{vbl}{HTML}{BBDEFB}\definecolor{finl}{HTML}{FFE0B2}
\renewcommand{\arraystretch}{1.9}
\newcommand{\titel}[2]{{\Huge\bfseries #1}\par\vspace{1mm}{\large #2}\par\vspace{2mm}\hrule\vspace{6mm}}
\begin{document}
"""
s=H
for c in ["5a","5b","5c","6a","6b","6c","6d"]:
    s+="\\titel{Klasse %s}{Sportfest Jahrgang 5 und 6 -- dein Plan}\n"%c
    g=vbgames(c)
    if c[0]=="5":
        s+="\\textbf{Fußball (Halle 2)}\\\\[2mm]\n\\begin{tabular}{|c|l|c|}\\hline\\rowcolor{fbl} Zeit & Spiel & Ergebnis\\\\\\hline\n"
        for t,a,b in f5:
            if c in (a,b):
                o=b if a==c else a
                s+="%s & %s gegen %s & \\hspace{3cm}\\\\\\hline\n"%(t,c,o)
        s+="\\end{tabular}\n\\vspace{8mm}\n\n"
    else:
        s+="Fußball: Die Jungs und Mädchen der %s spielen in den klassenübergreifenden Teams (siehe Teamplan).\n\n\\vspace{5mm}\n"%c
    s+="\\textbf{Völkerball (9:50 bis 11:18 Uhr)}\\\\[2mm]\n\\begin{tabular}{|c|c|l|l|c|}\\hline\\rowcolor{vbl} Runde & Zeit & Feld & Gegner & Ergebnis\\\\\\hline\n"
    for i,t,f,o in g:
        s+="%d & %s & %s & %s & \\hspace{3cm}\\\\\\hline\n"%(i,t,f,o)
    s+="\\end{tabular}\n\n\\vspace{6mm}\nSpielfrei in Runde(n): %s\n\n"%", ".join(str(i) for i in range(1,12) if i not in [x[0] for x in g])
    s+="\\vspace{4mm}\\colorbox{finl}{\\parbox{\\dimexpr\\textwidth-2\\fboxsep\\relax}{\\textbf{Finals:} 11:25 Uhr Völkerball-Finale, 11:40 Uhr Fußball-Finale, ca. 12:00 Uhr Siegerehrung. Bitte alle als Publikum in die Halle kommen.}}\n\\newpage\n"
for g,gn in (("J","Jungs"),("M","Mädchen")):
    s+="\\titel{Fußball Jahrgang 6 -- Teamplan %s}{Halle 1, 8:15 bis 9:27 Uhr, 5 Minuten Spiel + 1 Minute Wechsel, Pause 9:30 bis 9:50 Uhr}\n"%gn
    s+="\\begin{tabular}{|c|c|c|c|c|}\\hline\\rowcolor{fbl} Zeit & Team 1 & Team 2 & Team 3 & Team 4\\\\\\hline\n"
    for t,gg,a,b in fs:
        if gg!=g: continue
        row=[]
        for k in range(1,5):
            if k==a: row.append("gegen %d"%b)
            elif k==b: row.append("gegen %d"%a)
            else: row.append("\\textcolor{gray}{frei}")
        s+=t+" & "+" & ".join(row)+"\\\\\\hline\n"
    s+="\\end{tabular}\n\n\\vspace{6mm}Jedes Team: 3 Spiele, spielfrei jeweils bei den anderen Paarungen (Pause, Wechselspieler oder Schiedsgericht).\n\n\\vspace{4mm}Teamzusammensetzung: aus jeder Klasse (6a bis 6d) gleich viele %s.\n\\newpage\n"%gn
s+="\\end{document}\n"
open("plaene.tex","w").write(s)
