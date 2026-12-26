import Std

namespace Exterior

/-- Count pairs and extra incidences of the k outsiders.
    The number 'cross' counts added incidences outside the allowed lists. -/
theorem shortCut (k pairs cross holes r : Nat)
    (budget : pairs + cross + holes ≤ r)
    (defect : r+1 ≤ holes + k)
    (one : k = 1 → 1 ≤ cross)
    (two : k = 2 → pairs = 1)
    (many : 3 ≤ k → k ≤ pairs) :
    k = 2 ∧ cross = 0 ∧ holes+1 = r := by omega

theorem allLists (k pairs cross holes r : Nat)
    (budget : pairs + cross + holes ≤ r)
    (defect : r+2 ≤ holes + k)
    (two : k = 2 → pairs = 1)
    (many : 3 ≤ k → k ≤ pairs) : False := by omega

theorem pairsLarge (k : Nat) : 2*(k+3) ≤ (k+3)*(k+2) := by
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
  omega

theorem allParts (r q used doubles triples : Nat)
    (covered : used ≤ q)
    (size : q + r = used + doubles + 2*triples + 1)
    (budget : doubles + 3*triples + 1 ≤ r) :
    used = q ∧ doubles+1 = r ∧ triples = 0 := by omega

#print axioms shortCut
#print axioms allLists
#print axioms pairsLarge
#print axioms allParts
end Exterior
