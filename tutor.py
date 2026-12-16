from pathlib import Path
from rdflib import Graph, Namespace, RDF, RDFS, OWL, XSD, Literal
from fractions import Fraction
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from html import escape
import json
N=Namespace('https://example.org/algebracoach#')
P=Path(__file__).parent
SKILLS=['Addition','Multiplication','TwoStep']
ITEMS=[('Addition',1,3,8),('Addition',1,-4,2),('Addition',1,7,4),('Multiplication',3,0,12),('Multiplication',-2,0,10),('Multiplication',5,0,15),('TwoStep',2,3,11),('TwoStep',3,-2,10),('TwoStep',-2,5,11)]
def build():
 g=Graph(); g.bind('ac',N); g.add((N.Ontology,RDF.type,OWL.Ontology))
 for c in ['Skill','Question']: g.add((N[c],RDF.type,OWL.Class))
 for name,domain,ran in [('assesses','Question','Skill'),('requires','Skill','Skill')]:
  p=N[name]; g.add((p,RDF.type,OWL.ObjectProperty)); g.add((p,RDFS.domain,N[domain])); g.add((p,RDFS.range,N[ran]))
 for name,typ in [('coefficient',XSD.integer),('constant',XSD.integer),('rhs',XSD.integer),('prompt',XSD.string),('hint',XSD.string),('explanation',XSD.string)]:
  p=N[name]; g.add((p,RDF.type,OWL.DatatypeProperty)); g.add((p,RDFS.domain,N.Question)); g.add((p,RDFS.range,typ))
 for i,s in enumerate(SKILLS):
  g.add((N[s],RDF.type,N.Skill)); g.add((N[s],RDF.type,OWL.NamedIndividual)); g.add((N[s],RDFS.label,Literal({'Addition':'Additive equations','Multiplication':'Multiplicative equations','TwoStep':'Two-step equations'}[s])))
  if i: g.add((N[s],N.requires,N[SKILLS[i-1]]))
 for i,(s,a,b,c) in enumerate(ITEMS,1):
  q=N[f'Q{i:02}']; expr=('x' if a==1 else f'{a}x')+(f' + {b}' if b>0 else f' - {-b}' if b<0 else '')+f' = {c}'
  hint=(f'Subtract ({b}) from both sides first.' if b else 'Divide both sides by the coefficient.')
  expl=f'({c} - ({b})) / ({a}) = {Fraction(c-b,a)}. Apply the same operation to both sides.'
  g.add((q,RDF.type,N.Question)); g.add((q,RDF.type,OWL.NamedIndividual)); g.add((q,N.assesses,N[s]))
  for k,v in [('coefficient',a),('constant',b),('rhs',c),('prompt',expr),('hint',hint),('explanation',expl)]: g.add((q,N[k],Literal(v)))
 g.serialize(P/'algebra.owl',format='xml'); return g
class Tutor:
 def __init__(self,path=P/'algebra.owl'):
  self.g=Graph().parse(path,format='xml'); self.skills=sorted(self.g.subjects(RDF.type,N.Skill),key=str); self.mastered=set(); self.streak={s:0 for s in self.skills}; self.used={s:set() for s in self.skills}; self.attempts=0; self.correct=0; self.hinted=False; self.failed=False; self.last=''; self.select()
 def select(self):
  eligible=[s for s in self.skills if s not in self.mastered and set(self.g.objects(s,N.requires))<=self.mastered]
  if not eligible:
   if len(self.mastered)!=len(self.skills): raise ValueError('Unresolved prerequisites')
   self.skill=self.q=None; return
  self.skill=eligible[0]; qs=sorted(self.g.subjects(N.assesses,self.skill),key=str); available=[q for q in qs if q not in self.used[self.skill]]
  if not available: self.used[self.skill].clear(); available=qs
  self.q=available[0]; self.hinted=self.failed=False
 def val(self,k): return self.g.value(self.q,N[k]).toPython()
 def hint(self):
  if self.q is not None: self.hinted=True; self.last=self.val('hint')
 def answer(self,raw):
  if self.q is None: return
  try:
   if len(raw)>40: raise ValueError()
   ans=Fraction(raw.strip())
  except (ValueError,ZeroDivisionError): self.last='Enter a valid number, such as 4 or 3/2.'; return
  a,b,c=[self.val(k) for k in ('coefficient','constant','rhs')]; self.attempts+=1
  if a*ans+b!=c:
   self.streak[self.skill]=0; self.failed=True; self.last='Not quite. Substitute your answer into the equation and check both sides.'; return
  self.correct+=1; explanation=self.val('explanation'); s=self.skill; self.used[s].add(self.q)
  if self.hinted or self.failed: self.streak[s]=0
  else: self.streak[s]+=1
  # each question rotates; streak reflects consecutive correct distinct items within cycle
  if self.streak[s]>=2: self.mastered.add(s); self.last='Correct. '+explanation+' Skill mastered; prerequisites checked for the next topic.'
  else: self.last='Correct. '+explanation+' Practise another item in this skill.'
  self.select()
 def label(self,s): return str(self.g.value(s,RDFS.label))
 def render(self):
  e=escape; status=''.join(f'<div class="skill"><span>{e(self.label(s))}</span><b>{"Mastered" if s in self.mastered else ("In progress" if s==self.skill else "Locked")}</b></div>' for s in SKILLS_URI)
  panel=('<h2>All three skills mastered</h2><p>Reset to practise again.</p>' if self.q is None else f'<p class="tag">CURRENT SKILL · {e(self.label(self.skill))}</p><h2>Solve for x</h2><div class="equation">{e(self.val("prompt"))}</div><form method="post"><label for="answer">Your answer (x)</label><input id="answer" name="answer" placeholder="e.g. 4" autocomplete="off"><button name="action" value="submit">Check answer</button><button class="secondary" name="action" value="hint">Get a hint</button></form><p class="small">Two consecutive correct answers without hints or errors unlock the next skill.</p>')
  return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AlgebraCoach</title><style>body{{font:18px Arial,sans-serif;background:#edf3f7;color:#18324a;margin:0}}header{{background:#13354b;color:white;padding:26px 7%;font-size:28px;font-weight:bold}}header small{{display:block;font-size:15px;font-weight:normal;margin-top:7px}}main{{max-width:1050px;margin:36px auto;padding:0 20px;display:grid;grid-template-columns:2fr 1fr;gap:20px}}section,aside{{background:white;border:1px solid #d5e1e7;border-radius:14px;padding:28px}}.tag,.small{{color:#476575;font-size:14px}}h2{{margin:15px 0}}.equation{{font-size:42px;font-weight:bold;background:#edf7f6;padding:24px;border-radius:10px;margin:20px 0}}label{{display:block;font-size:16px;margin-bottom:8px}}input{{font:inherit;width:92%;padding:12px;border:1px solid #8094a0;border-radius:6px}}button{{font:inherit;background:#12655e;color:white;border:0;padding:12px 15px;border-radius:6px;margin:12px 7px 0 0;cursor:pointer}}button.secondary{{background:#e4edf3;color:#18324a}}.skill{{padding:14px 0;border-bottom:1px solid #dce6eb;font-size:15px}}.skill b{{display:block;color:#12655e;margin-top:5px}}.feedback{{background:#fff5de;padding:14px;border-radius:8px;margin-top:15px;line-height:1.5}}@media(max-width:750px){{main{{grid-template-columns:1fr}}}}</style><header>AlgebraCoach<small>Ontology-guided practice · Linear equations</small></header><main><section>{panel}<div role="status" class="feedback">{e(self.last or 'Start by solving the equation. You can request a hint.')}</div></section><aside><h2>Your progress</h2><p>{len(self.mastered)} of 3 skills mastered</p>{status}<p>Valid attempts: {self.attempts}<br>Correct: {self.correct}</p><form method="post"><button class="secondary" name="action" value="reset">Reset session</button></form></aside></main></html>'''
SKILLS_URI=[N[s] for s in SKILLS]
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  data=self.server.tutor.render().encode(); self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(data)
 def do_POST(self):
  size=int(self.headers.get('Content-Length','0'))
  if size>4096: self.send_error(413); return
  d=parse_qs(self.rfile.read(size).decode(),keep_blank_values=True); action=d.get('action',[''])[0]
  if action=='reset': self.server.tutor=Tutor()
  elif action=='hint': self.server.tutor.hint()
  elif action=='submit': self.server.tutor.answer(d.get('answer',[''])[0])
  self.send_response(303); self.send_header('Location','/'); self.end_headers()
if __name__=='__main__':
 if not (P/'algebra.owl').exists(): build()
 server=HTTPServer(('127.0.0.1',8765),Handler); server.tutor=Tutor(); print('Open http://127.0.0.1:8765'); server.serve_forever()
