import sys; from shot import *
with sync_playwright() as p:
    for w,h,t in ((1024,600,0),(844,390,1),(667,375,1),(360,640,1)):
        b,pg=open_page(p,w,h,bool(t)); pg.wait_for_function('window.READY',timeout=280000); r=[]
        for q in ('menu','opts','over','pause'):
            r.append(pg.evaluate("""q=>{ const $=i=>document.getElementById(i); for(const k of ['title','menu','pause','over']) $(k).hidden=true; const id=q==='opts'?'menu':q; $(id).hidden=false; if(q==='opts') $('opts').hidden=false; else if($('opts')) $('opts').hidden=true; if(q==='over'){ $('why').textContent='Cut and pasted'; $('res').textContent='You ran 1204 metres. Your furthest is 2310.'; $('retry').hidden=false; $('retry').textContent='Try The Crimson Ascent again'; } const e=$(id); return q+' '+(e.scrollHeight-e.clientHeight)+(e.scrollWidth>e.clientWidth?' WIDE '+(e.scrollWidth-e.clientWidth):''); }""",q))
        print(w,h,r,flush=True); b.close()
