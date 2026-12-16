import unittest
from tutor import Tutor, N, SKILLS_URI
from fractions import Fraction
from rdflib import RDF
class Tests(unittest.TestCase):
 def setUp(self): self.t=Tutor()
 def solve(self): self.t.answer(str(Fraction(self.t.val('rhs')-self.t.val('constant'),self.t.val('coefficient'))))
 def test_ontology(self):
  self.assertEqual(len(list(self.t.g.subjects(RDF.type,N.Question))),9); self.assertEqual(len(self.t.skills),3); self.assertEqual(self.t.skill,N.Addition)
 def test_correct(self): self.solve(); self.assertEqual(self.t.streak[N.Addition],1); self.assertEqual(self.t.correct,1)
 def test_wrong(self): self.t.answer('999'); self.assertEqual(self.t.streak[N.Addition],0); self.assertTrue(self.t.failed); self.assertEqual(self.t.attempts,1)
 def test_invalid(self): self.t.answer('hello'); self.assertEqual(self.t.attempts,0); self.assertIn('valid number',self.t.last)
 def test_hint(self): self.t.hint(); self.solve(); self.assertEqual(self.t.streak[N.Addition],0)
 def test_recovery(self): self.solve(); self.t.answer('999'); self.solve(); self.assertEqual(self.t.streak[N.Addition],0)
 def test_unlock(self): self.solve(); self.solve(); self.assertEqual(self.t.skill,N.Multiplication); self.assertIn(N.Addition,self.t.mastered)
 def test_complete(self):
  for _ in range(6): self.solve()
  self.assertIsNone(self.t.q); self.assertEqual(len(self.t.mastered),3)
 def test_negative(self):
  for _ in range(3): self.solve()
  self.assertEqual(self.t.val('coefficient'),-2); self.solve(); self.assertEqual(self.t.skill,N.TwoStep)
 def test_reset(self): self.solve(); new=Tutor(); self.assertEqual(new.attempts,0); self.assertFalse(new.mastered)
if __name__=='__main__': unittest.main(verbosity=2)
