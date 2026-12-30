import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace IncidentPairs

open Finset

/-- At a directed internal arc with both upper pair inequalities. -/
theorem arc (x y z : ℝ) (left : z ≤ x) (right : z ≤ y) :
    max 0 (x-y) ≤ x-z :=
  max_le (by linarith) (by linarith)

/-- A common finite level distribution. The nested indicators determine
    the oriented crossing probability, including ties. -/
theorem layer {ι : Type} (I : Finset ι) (p A B : ι → ℝ)
    (x y : ℝ)
    (ha : ∑ r ∈ I, p r * A r = x)
    (hb : ∑ r ∈ I, p r * B r = y)
    (ab : x ≤ y → ∀ r ∈ I, A r ≤ B r)
    (ba : y ≤ x → ∀ r ∈ I, B r ≤ A r) :
    ∑ r ∈ I, p r * max 0 (A r - B r) = max 0 (x-y) := by
  rcases le_total x y with h|h
  · rw [max_eq_left (sub_nonpos.mpr h)]
    apply sum_eq_zero
    intro r hr
    rw [max_eq_left (sub_nonpos.mpr (ab h r hr)), mul_zero]
  · rw [max_eq_right (sub_nonneg.mpr h), ← ha, ← hb, ← sum_sub_distrib]
    apply sum_congr rfl
    intro r hr
    rw [max_eq_right (sub_nonneg.mpr (ba h r hr)), mul_sub]

/-- If every listed cut costs at least L, then so does their average.
    No rounded assignment needs to minimize the original function. -/
theorem bound {ι : Type} (I : Finset ι) (p c : ι → ℝ)
    (hp : ∀ r ∈ I, 0 ≤ p r) (one : ∑ r ∈ I, p r = 1)
    (L : ℝ) (lo : ∀ r ∈ I, L ≤ c r) :
    L ≤ ∑ r ∈ I, p r * c r := by
  calc
    L = ∑ r ∈ I, p r * L := by rw [← sum_mul, one, one_mul]
    _ ≤ _ := sum_le_sum (fun r hr => mul_le_mul_of_nonneg_left (lo r hr) (hp r hr))

/-- The two directed arc lengths on the doubled graph dominate
    the positive and negative pair penalties after averaging. -/
theorem double (r s u v : ℝ) :
    let x := (r + 1 - s) / 2
    let y := (u + 1 - v) / 2
    2 * |x - y| ≤ |r - u| + |s - v| ∧
    2 * |x + y - 1| ≤ |r - v| + |s - u| := by
  dsimp
  constructor
  · have a := abs_le.mp (le_refl |r-u|)
    have b := abs_le.mp (le_refl |s-v|)
    apply le_of_sub_nonpos
    rcases le_total 0 ((r+1-s)/2 - (u+1-v)/2) with h|h
    · rw [abs_of_nonneg h]; linarith
    · rw [abs_of_nonpos h]; linarith
  · have a := abs_le.mp (le_refl |r-v|)
    have b := abs_le.mp (le_refl |s-u|)
    rcases le_total 0 ((r+1-s)/2 + (u+1-v)/2 - 1) with h|h
    · rw [abs_of_nonneg h]; linarith
    · rw [abs_of_nonpos h]; linarith

#print axioms arc
#print axioms layer
#print axioms bound
#print axioms double

end IncidentPairs
