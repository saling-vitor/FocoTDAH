"""Validate approved masters and stage production WebP without committing or publishing."""
import argparse, hashlib, json, re, shutil
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
PLAN=ROOT/'docs/atlas_art_catalog.json'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load_registry(root):
    return json.loads(re.search(r'const FINAL_ART=Object.freeze\((\{.*?\})\);',(root/'assets/js/atlas-ui.js').read_text(encoding='utf-8')).group(1))
def validate(master):
    with Image.open(master) as im:
        if im.format!='PNG' or im.mode!='RGBA': raise ValueError('PNG RGBA obrigatório')
        if max(im.size)<1024 or min(im.size)<600: raise ValueError('resolução insuficiente: mínimo 1024 no lado maior e 600 no menor')
        if max(im.size)>8192: raise ValueError('dimensão acima do limite de segurança')
        alpha=im.getchannel('A')
        lo,hi=alpha.getextrema()
        if lo!=0 or hi!=255: raise ValueError('transparência e conteúdo opaco obrigatórios')
        if any(alpha.getpixel(xy)!=0 for xy in [(0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)]): raise ValueError('cantos devem ser transparentes')
        return im.copy()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,required=True,help='Diretório dos PNGs mestres')
    p.add_argument('--approvals',type=Path,required=True,help='JSON {id: {sha256: ..., approved: true}} após revisão visual humana')
    p.add_argument('--output',type=Path,required=True,help='Diretório novo, fora do repositório')
    a=p.parse_args()
    if a.output.exists(): raise SystemExit('Saída deve ser nova')
    if a.output.resolve().is_relative_to(ROOT.resolve()): raise SystemExit('Saída deve ficar fora do repositório')
    plan=json.loads(PLAN.read_text(encoding='utf-8'))['items']
    allowed={i['id']:i for i in plan}
    approvals=json.loads(a.approvals.read_text(encoding='utf-8'))
    if not isinstance(approvals,dict) or not approvals: raise SystemExit('Nenhuma aprovação explícita recebida')
    registry=load_registry(ROOT)
    source_files={i['filename'].lower():i['id'] for i in plan}
    files={}
    for f in a.input.iterdir():
        if f.is_file() and f.suffix.lower()=='.png':
            if f.name.lower() not in source_files: raise SystemExit('PNG não catalogado: '+f.name)
            ident=source_files[f.name.lower()]
            if ident in files: raise SystemExit('ID duplicado: '+ident)
            files[ident]=f
    validated={}
    seen={v.get('master_sha256') for v in registry.values()}
    for ident,record in approvals.items():
        if ident not in allowed or ident not in files: raise SystemExit('ID desconhecido ou PNG ausente: '+ident)
        if not isinstance(record,dict) or record.get('approved') is not True: raise SystemExit('Aprovação não explícita: '+ident)
        if ident in registry: raise SystemExit('ID já integrado; substituição exige revisão específica: '+ident)
        src=files[ident];h=digest(src)
        if record.get('sha256')!=h: raise SystemExit('Hash de aprovação divergente: '+ident)
        if h in seen: raise SystemExit('Arte duplicada: '+ident)
        seen.add(h)
        with validate(src) as im:
            validated[ident]=(src,h,list(im.size))
    a.output.mkdir(parents=True)
    try:
        for ident,(src,h,original_size) in validated.items():
            if digest(src)!=h: raise ValueError('PNG alterado após aprovação: '+ident)
            im=validate(src)
            rel='assets/atlas-final/'+ident+'.webp'
            dst=a.output/rel;dst.parent.mkdir(parents=True,exist_ok=True)
            im.thumbnail((1024,1024),Image.Resampling.LANCZOS)
            im.save(dst,'WEBP',lossless=True,method=6,exact=True)
            with Image.open(dst) as result:
                assert result.mode=='RGBA' and result.getchannel('A').getextrema()==(0,255)
            if digest(dst) in {v['sha256'] for v in registry.values()}: raise ValueError('Derivada duplicada: '+ident)
            im.close()
            registry[ident]={'path':rel,'sha256':digest(dst),'master_sha256':h,'master_size':original_size,'web_size':list(im.size)}
        (a.output/'registry.json').write_text(json.dumps(registry,sort_keys=True,indent=2)+'\n',encoding='utf-8')
        (a.output/'integration.json').write_text(json.dumps({'base':json.loads(PLAN.read_text(encoding='utf-8'))['base'],'approved_now':sorted(validated),'approved_total':len(registry),'pending':sorted(set(allowed)-set(registry)),'cache_files':sorted(v['path'] for v in registry.values()),'distribution_hashes':95+len(registry)},indent=2)+'\n',encoding='utf-8')
    except BaseException:
        shutil.rmtree(a.output,ignore_errors=True)
        raise
    print(f'{len(validated)} staged; {len(registry)}/114 approved. No repository modification.')
if __name__=='__main__': main()
