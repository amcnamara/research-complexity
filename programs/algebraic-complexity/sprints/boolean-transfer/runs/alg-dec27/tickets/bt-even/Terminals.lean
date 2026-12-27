import Std

/-!
Binary implications on the exposed terminal face. Variables with two
capitals are not needed: aB denotes the indicator of the edge from
a to the terminal B, and ab is an intermediate edge.
-/
namespace TerminalProjection

theorem opposite (aB bB bC cC cA dA dB ab bc cd : Nat)
    (ha : aB ≤ 1) (hb : bB + bC = 1) (hc : cC + cA = 1) (hd : dA + dB = 1)
    (step₁ : 2 * ab = aB + bB)
    (step₂ : 2 * bc = bC + cC)
    (step₃ : 2 * cd = cA + dA) :
    aB = bB ∧ bC = cC ∧ cA = dA ∧ aB + dB = 1 := by
  omega

theorem correlation (x y other same different : Nat)
    (hx : x ≤ 1) (hy : y ≤ 1) (ho : other + y = 1)
    (s : 0 < same → x = y) (d : 0 < different → x = other)
    (tight : same + different = 1) :
    2 * (x * y) + different = x + y := by
  rcases (show x = 0 ∨ x = 1 by omega) with rfl | rfl <;> simp <;> omega

#print axioms opposite
#print axioms correlation
end TerminalProjection
