import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedBalance
open Finset

/-- Extra squares for a single arbitrary first-input linear form.
Use all ordered pairs with weight 1/2. -/
theorem complete {ι : Type*} (s : Finset ι) (a z : ι → ℝ) :
    (∑ i ∈ s, a i * z i)^2 +
    (∑ i ∈ s, ∑ j ∈ s, (a i * z j - a j * z i)^2) / 2 =
    (∑ i ∈ s, a i ^ 2) * (∑ i ∈ s, z i ^ 2) := by
  have h : (∑ i ∈ s, ∑ j ∈ s, (a i * z j - a j * z i)^2) =
      2 * ((∑ i ∈ s, a i ^ 2) * (∑ i ∈ s, z i ^ 2)) -
      2 * ((∑ i ∈ s, a i * z i) * (∑ i ∈ s, a i * z i)) := by
    calc
      _ = ∑ i ∈ s, ∑ j ∈ s,
        (a i ^ 2 * z j ^ 2 + z i ^ 2 * a j ^ 2 - 2 * (a i*z i * (a j*z j))) := by
        refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
        ring
      _ = _ := by
        simp only [sum_sub_distrib, sum_add_distrib, ← mul_sum, ← sum_mul]
        ring
  rw [h]
  ring

/-- At a recursion node the extra readings stop immediately. -/
theorem stop (c base children extra : ℝ) (s : ℕ)
    (h : children + extra = c * base) :
    c^s * children + c^s * extra = c^(s+1) * base := by
  rw [← mul_add, h, pow_succ, mul_assoc]

/-- Direct correction when a column has incompatible flags. -/
theorem incompatible {x y v r s d : ℝ}
    (hi : v ≤ 1) (sum : x+y-1 ≤ v)
    (r0 : 0 ≤ r*y) (r1 : r*y ≤ y) (s0 : 0 ≤ s*x) (s1 : s*x ≤ x)
    (hd : 1 ≤ d) : |v-r*y-s*x| ≤ d := by
  rw [abs_le]
  constructor <;> linarith

/-- Separate the column residual, signed changes and local disagreement budget. -/
theorem charges (t z loss d e v x y p q r s : ℝ) :
    t * (loss + e) - z * (v - p*y - q*x) =
    (t*d - z*(v - r*y - s*x)) + t*(e + loss - d)
        + z*(p-r)*y + z*(q-s)*x := by ring

/-- The two changes to an indicator of state 1 fit into two units. -/
theorem reserve (gap demand t e sx sy cap : ℝ)
    (ht : 0 ≤ t) (hc : 0 ≤ cap)
    (hs : sx^2 + sy^2 ≤ 2*e)
    (hg : (demand+2*cap)*t*e ≤ gap) :
    0 ≤ gap - demand*t*e - cap*t*(sx^2+sy^2) := by
  have k := mul_le_mul_of_nonneg_left hs (mul_nonneg hc ht)
  linarith only [hg, k]

#print axioms complete
#print axioms stop
#print axioms charges
#print axioms incompatible
#print axioms reserve

end MixedBalance
