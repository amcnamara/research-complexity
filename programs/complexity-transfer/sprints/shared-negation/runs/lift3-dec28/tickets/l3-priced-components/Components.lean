import Mathlib.Data.Nat.Basic

namespace PricedComponents

/-- h counts the elements in H. The basis selects p in L and q in H. -/
theorem surplus {h q p u w d : ℕ} (few : p ≤ u)
    (enough : h ≤ p + q + w) (remaining : d ≤ u + (h - q)) :
    d ≤ 2 * (u + w) := by
  omega

/-- Independent disjoint square circuits require one unit each,
either on the low-rank side or in the nullity on the other side. -/
theorem squares {n touched r z : ℕ} (hit : touched ≤ r)
    (miss : n - touched ≤ z) : n ≤ r+z := by
  omega

#print axioms surplus
#print axioms squares
end PricedComponents
