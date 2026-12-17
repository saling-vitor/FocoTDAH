"""Com PYTHONPATH=tests/classica, toda página de teste abre na interface anterior (V4.2).
Os testes herdados seguem provando dados, cronômetro, cópias, nuvem e telas originais.
A interface nova tem teste próprio: tests/foco_v5.py, executado sem este módulo."""
try:
 from playwright.sync_api import Browser,BrowserType
 SCRIPT="try{localStorage.getItem('foco.interface')||localStorage.setItem('foco.interface','classica')}catch{}"
 _context,_page,_persistent=Browser.new_context,Browser.new_page,BrowserType.launch_persistent_context
 def new_context(self,*a,**k):
  c=_context(self,*a,**k);c.add_init_script(SCRIPT);return c
 def new_page(self,*a,**k):
  p=_page(self,*a,**k);p.add_init_script(SCRIPT);return p
 def persistent(self,*a,**k):
  c=_persistent(self,*a,**k);c.add_init_script(SCRIPT);return c
 Browser.new_context,Browser.new_page,BrowserType.launch_persistent_context=new_context,new_page,persistent
except ImportError:pass
