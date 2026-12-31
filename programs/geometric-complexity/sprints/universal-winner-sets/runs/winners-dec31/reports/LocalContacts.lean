import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace LocalContacts

/-- Once one label in the hit set is fixed at one, no other can have mass. -/
theorem one (s t : ℝ) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (h : 1 - (1+s) + 2*(s+t) = 0) : s = 0 := by linarith

/-- The four local atoms give the required pair moment. -/
theorem atoms (x y z : ℝ) (a : 0 ≤ z) (b : z ≤ x) (c : z ≤ y)
    (d : x+y-1 ≤ z) :
    0 ≤ z ∧ 0 ≤ x-z ∧ 0 ≤ y-z ∧ 0 ≤ 1-x-y+z ∧
    z+(x-z)+(y-z)+(1-x-y+z) = 1 := by
  refine ⟨a, sub_nonneg.mpr b, sub_nonneg.mpr c, ?_, ?_⟩ <;> linarith

/-- After fixing at most p labels the remaining mass can cover two singles. -/
theorem residual (p s : ℝ) (h : s ≤ p) : 2 ≤ p+2-s := by linarith

/-- Clique loss is nonnegative for each integral cardinality. -/
theorem clique (t : ℕ) :
    (0:ℝ) ≤ 1 - (t:ℝ) + (t:ℝ)*((t:ℝ)-1)/2 := by
  cases t with
  | zero => norm_num
  | succ t =>
    cases t with
    | zero => norm_num
    | succ t =>
      push_cast
      nlinarith [show 0 ≤ (t:ℝ) by positivity]

/-- Gap after multiplying the winning-face inequality by p+2. -/
theorem missing (p : ℝ) : p+3 - (p+2) = 1 := by ring

#print axioms one
#print axioms atoms
#print axioms residual
#print axioms clique
#print axioms missing
end LocalContacts
