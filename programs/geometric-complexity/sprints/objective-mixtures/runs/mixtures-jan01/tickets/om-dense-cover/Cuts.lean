import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Cuts

/-- At a node missing one of the path separations, its other
contributions can be charged to the two internal labels. -/
theorem path_node (a b c x y : ℝ)
    (ha : a ≤ x) (hb : b ≤ x)
    (hb' : b ≤ y) (hc : c ≤ y) (miss : a = 0 ∨ b = 0 ∨ c = 0) :
    a + b + c ≤ x + y := by
  rcases miss with h | h | h <;> linarith

theorem path {I : Type} (s : Finset I) (a b c x y : I → ℝ)
    (localBound : ∀ i ∈ s, a i + b i + c i ≤ x i + y i)
    (hx : ∑ i ∈ s, x i ≤ 1) (hy : ∑ i ∈ s, y i ≤ 1)
    (u v w : ℝ)
    (hu : u ≤ ∑ i ∈ s, a i) (hv : v ≤ ∑ i ∈ s, b i)
    (hw : w ≤ ∑ i ∈ s, c i) : 1 ≤ (1-u) + (1-v) + (1-w) := by
  have h := Finset.sum_le_sum localBound
  simp only [Finset.sum_add_distrib] at h
  linarith

theorem fraction (bad u : ℝ) (hu : 1-u ≤ 1/24)
    (h : bad ≤ 3*(1-u)) : 7/8 ≤ 1-bad := by linarith

theorem overlap (D s t common : ℝ)
    (hs : 3*D/4 - D/16 ≤ s) (ht : 3*D/4 - D/16 ≤ t)
    (h : s + t ≤ D + common) : 3*D/8 ≤ common := by linarith

def reading (x y z : Bool) : ℝ :=
  (if x = y then -1 else 0) + (if x = z then 1 else 0) +
  (if y = z then 1 else 0)

theorem binary_slack (x y z : Bool) :
    1 - reading x y z = (if x = y ∧ y ≠ z then 2 else 0) := by
  cases x <;> cases y <;> cases z <;> simp [reading] <;> norm_num

theorem rectangles (R A t : ℝ) (ht : 0 < t)
    (h : R*(t/4) ≤ A*(5*t/8)) : 2*R/5 ≤ A := by
  apply le_of_mul_le_mul_right _ ht
  linarith

#print axioms path_node
#print axioms path
#print axioms fraction
#print axioms overlap
#print axioms binary_slack
#print axioms rectangles

end DenseCover.Cuts
