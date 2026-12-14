#!/usr/bin/env python3
"""Generate docs/journey-dark.png and docs/journey-light.png (run from the repo root, needs cairosvg)."""
import cairosvg, sys
F='font-family="Inter, DejaVu Sans, sans-serif"'
TH={"dark":dict(bg="#1C1A19",txt="#F3EFE9",mut="#9C958C",f_back="#3A3836",f_front="#4A4744",p_back="#C9661B",p_front="#FF8C28",rule="#2E2C2A"),
    "light":dict(bg="#F3EFE9",txt="#1C1A19",mut="#6E6860",f_back="#2B2D31",f_front="#3D4046",p_back="#D96F14",p_front="#FF8C28",rule="#E2DCD3")}
FOL=[("DevOps-Learning","45 PDFs · 2 tracks"),("Linux","7 PDFs · 2 books"),("OpenShift","9 PDFs · 9 modules"),("Projects","6 projects")]
def folder(x,y,w,h,back,front):
    tw=w*0.38; r=14
    o=f'<path d="M{x+r} {y} H{x+tw-10} Q{x+tw} {y} {x+tw+8} {y+10} L{x+tw+18} {y+22} H{x+w-r} Q{x+w} {y+22} {x+w} {y+22+r} V{y+h-r} Q{x+w} {y+h} {x+w-r} {y+h} H{x+r} Q{x} {y+h} {x} {y+h-r} V{y+r} Q{x} {y} {x+r} {y} Z" fill="{back}"/>'
    o+=f'<rect x="{x}" y="{y+40}" width="{w}" height="{h-40}" rx="{r}" fill="{front}"/>'
    return o
PR=["DevSecOps on EKS","HA Kubernetes","AWS · Terraform","Ansible","Hardened Image","Magistrala"]
def make2(theme):
    c=TH[theme];W,H=1600,580;b=[f'<rect width="100%" height="100%" fill="{c["bg"]}"/>']
    n=4;fw=250;gap=(W-280-n*fw)/(n-1)
    for i,(name,sub) in enumerate(FOL):
        x=140+i*(fw+gap);y=60;pj=name=="Projects"
        b.append(folder(x,y,fw,190,c["p_back"] if pj else c["f_back"],c["p_front"] if pj else c["f_front"]))
        b.append(f'<text x="{x+fw/2}" y="{y+250}" {F} font-size="26" font-weight="700" fill="{c["txt"]}" text-anchor="middle">{name}</text>')
        b.append(f'<text x="{x+fw/2}" y="{y+290}" {F} font-size="24" font-weight="600" fill="{c["mut"]}" text-anchor="middle">{sub}</text>')
    px=140+3*(fw+gap)+fw/2  # projects folder center
    by=410; cw=196; cg=(W-280-6*cw)/5
    b.append(f'<path d="M{px} 372 V{by}" stroke="{c["p_front"]}" stroke-width="2.5"/>')
    xs=[140+k*(cw+cg)+cw/2 for k in range(6)]
    b.append(f'<path d="M{xs[0]} {by} H{xs[-1]}" stroke="{c["p_front"]}" stroke-width="2.5"/>')
    for k,(x,p) in enumerate(zip(xs,PR)):
        b.append(f'<path d="M{x} {by} V{by+40}" stroke="{c["p_front"]}" stroke-width="2.5"/>')
        b.append(f'<rect x="{x-cw/2}" y="{by+40}" width="{cw}" height="64" rx="12" fill="{c["f_front"]}"/>')
        b.append(f'<text x="{x}" y="{by+79}" {F} font-size="18" font-weight="650" fill="#F3EFE9" text-anchor="middle">{p}</text>')
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(b)}</svg>'
    cairosvg.svg2png(bytestring=s.encode(),write_to=f"docs/journey-{theme}.png")
for t in TH: make2(t)
