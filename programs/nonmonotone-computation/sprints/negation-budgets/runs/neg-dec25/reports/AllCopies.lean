import Std

namespace AllCopies

/-- Two unary populations, the same comparison wires for every copy. -/
theorem oddCut (s y j t : Nat) (bound : y ≤ t) :
    2 * j + 1 ≤ 2 * s + (if y = t then 1 else 0) ↔
      j + 1 ≤ s ∨ (j ≤ s ∧ j + t ≤ s + y) := by
  split <;> omega

/-- Counting AND by zero failures commutes with Boolean dualization. -/
theorem dualAnswer (s t : Nat) (h : s ≤ t) :
    (!(decide (s = t))) = decide (0 < t - s) := by
  apply Bool.eq_iff_iff.mpr
  simp only [Bool.not_eq_true', decide_eq_false_iff_not, decide_eq_true_eq]
  omega

/-- The two branches at a coordinate occupy disjoint consecutive rank ranges. -/
theorem rankStep (a b r : Nat) (h : r < a + b) :
    (r < a ∨ (a ≤ r ∧ r - a < b ∧ a + (r - a) = r)) := by
  omega

#print axioms oddCut
#print axioms dualAnswer
#print axioms rankStep

end AllCopies
