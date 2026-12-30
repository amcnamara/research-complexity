import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CommonCorrections

/-- A winning linear form at one endpoint must also win at the other if
    the support is affine all the way past the first endpoint. -/
theorem extrapolate (t h k r a b c : ℝ) (ht : 0 < t)
    (support : r = (1+t)*h-t*k) (score : c = (1+t)*a-t*b)
    (bnd : b ≤ k) (ext : c ≤ r) (win : a = h) : b = k := by
  by_contra ne
  have lt := lt_of_le_of_ne bnd ne
  have p := mul_lt_mul_of_pos_left lt ht
  rw [win] at score
  linarith

/-- A symmetric unit cut pair plus signed unary contributions. -/
theorem oriented_pair (a b : ℝ)
    (ha : a=0 ∨ a=1) (hb : b=0 ∨ b=1) :
    a-b-|a-b| = -2 * (1-a)*b := by
  rcases ha with h|h <;> rcases hb with g|g <;> rw [h,g] <;> norm_num

/-- Adding the same positive capacity to both terminals preserves the
    desired unary after offsetting the source capacity. -/
theorem terminal_cost (s t x : ℝ) :
    (s+1) - ((s+1)*(1-x)+(t+1)*x) = (s-t)*x := by ring

#print axioms extrapolate
#print axioms oriented_pair
#print axioms terminal_cost
end CommonCorrections
