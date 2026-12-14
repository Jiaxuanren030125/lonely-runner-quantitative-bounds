"""Regenerate the two optional vector figures from studies P2 and P3 with ReportLab."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

def figure_p2(path):
    c = Canvas(str(path), pagesize=(430, 112), invariant=1)
    c.setAuthor("Jiaxuan Ren")
    c.setTitle("An exit followed by an entry, with positive center displacement")
    ink, sea, quiet = (HexColor(h) for h in ("#12394D", "#08786E", "#445D6C"))
    def label(x, y, s, col=ink, size=9, face="Helvetica"):
        c.setFillColor(col)
        c.setFont(face, size)
        c.drawCentredString(x, y, s)
    c.setStrokeColor(HexColor("#9DB6BF"))
    c.line(6, 82, 424, 82)
    c.line(6, 43, 424, 43)
    for x in (75, 364):
        c.setDash(2, 2)
        c.line(x, 21, x, 96)
        c.setDash()
    for x1, x2, y, col, shade, s in [
        (40, 248, 82, ink, "#D7E7EE", "initial interval"),
        (176, 392, 43, sea, "#D1EBE7", "entering interval")]:
        c.setStrokeColor(col)
        c.setFillColor(HexColor(shade))
        c.rect(x1, y-5.5, x2-x1, 11, fill=1, stroke=1)
        mid = (x1+x2)/2
        c.line(mid, y-8, mid, y+8)
        label(mid, y+12, s, col, 9, "Helvetica-Bold")
    c.setStrokeColor(quiet)
    c.setLineWidth(.6)
    for x, y, col in [(75,82,ink),(364,43,sea)]:
        c.setFillColor(col)
        c.circle(x,y,3,fill=1,stroke=0)
    c.line(144,64,284,64)
    c.line(144,60,144,68)
    c.line(284,64,280,67)
    c.line(284,64,280,61)
    label(214, 66.5, "center shift > 0", quiet, 8.7)
    label(75, 8, "starting time", ink, 9, "Helvetica-Bold")
    label(364, 8, "time of transfer", sea, 9, "Helvetica-Bold")
    c.showPage()
    c.save()


def figure_p3(path):
    c=Canvas(str(path),pagesize=(430,118),invariant=1)
    c.setAuthor("Jiaxuan Ren")
    c.setTitle("Forced coverage in two separated windows")
    ink,sea,quiet,rich=(HexColor(x) for x in ("#12394D","#08786E","#445D6C","#A45828"))
    def label(x,y,s,color=quiet,bold=False,size=8.6):
        c.setFillColor(color)
        c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
        c.drawCentredString(x,y,s)
    c.setFillColor(HexColor("#F3F7F8"))
    c.rect(0,0,430,118,stroke=0,fill=1)
    c.setStrokeColor(HexColor("#ADBBC1"))
    c.setLineWidth(.6)
    c.line(13,35,417,35)
    for x in (15,145,396):
        c.setFillColor(HexColor("#E3EDF1" if x<200 else "#F1E4D9"))
        c.rect(x,36,19,60,stroke=0,fill=1)
    for x1,x2,y,col,s in [(15,116,80,ink,"First group"),(125,289,60,sea,"Second group")]:
        c.setLineWidth(2.1)
        c.setStrokeColor(col)
        c.line(x1,y,x2,y)
        c.setLineWidth(1.2)
        c.line(x1,y-3,x1,y+3)
        c.line(x2,y-3,x2,y+3)
        label((x1+x2)/2,y+6,s,col,True)
    c.setStrokeColor(rich)
    c.setLineWidth(.7)
    c.setDash(2,2)
    c.line(289,35,289,95)
    c.setDash()
    label(292,101,"Latest possible end",rich,True)
    label(28,22,"Start",ink,True)
    label(154.5,22,"Second window",sea,True)
    label(390,22,"Final window",rich,True)
    label(215,6,"Logarithmic time increases from left to right. Positions are schematic.",quiet,False,8)
    c.showPage()
    c.save()

if __name__ == "__main__":
    d = Path(__file__).resolve().parent
    figure_p2(d/'transfer-figure.pdf')
    figure_p3(d/'two-windows.pdf')
