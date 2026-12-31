import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonFaces
open Finset

theorem deviation {α : Type*} (items : Finset α) (err step : α → ℝ)
    (hs : ∀ i ∈ items, step i = -1 ∨ step i = 0 ∨ step i = 1) :
    -(∑ i ∈ items, |err i|) ≤ ∑ i ∈ items, step i * err i := by
  rw [← Finset.sum_neg_distrib]
  apply sum_le_sum
  intro i hi
  rcases hs i hi with h | h | h
  · rw [h, neg_one_mul]
    exact neg_le_neg (le_abs_self _)
  · rw [h, zero_mul]
    exact neg_nonpos.mpr (abs_nonneg _)
  · rw [h, one_mul]
    exact neg_abs_le _

theorem full_payment (a e p g : ℝ) (he : 0 ≤ e)
    (hp : 1 ≤ p) (hg : p*a-e ≤ g) :
    p*(a-e) ≤ g := by
  linarith [mul_nonneg (sub_nonneg.mpr hp) he]

theorem slot (u v : ℝ) : 2*max u v - (u+v) = |u-v| := by
  rcases le_total u v with h|h
  · rw [max_eq_right h, abs_of_nonpos (by linarith)]
    ring
  · rw [max_eq_left h, abs_of_nonneg (by linarith)]
    ring

theorem remove_scale (z d err : ℝ) (ha : 0 < z+d-err) :
    z + d - max 0 (z+d-err) = err := by
  rw [max_eq_right ha.le]
  ring

/-- The scale disappears from every within-band defect. -/
theorem same_band (z u v f : ℝ)
    (hs : 0 ≤ 2*z + u+v - 4*|u-v|) :
    |(-2*z+f) + max 0 ((z+u)+(z+v)-3*|(z+u)-(z+v)|)| +
     (max 0 ((z+u)+(z+v)-3*|(z+u)-(z+v)|) -
      max 0 ((z+u)+(z+v)-4*|(z+u)-(z+v)|)) =
    |f+u+v-3*(|u-v|)| + |u-v| := by
  rw [show z+u-(z+v) = u-v by ring,
      max_eq_right (by linarith [abs_nonneg (u-v)] : 0 ≤ z+u+(z+v)-3*|u-v|),
      max_eq_right (by linarith : 0 ≤ z+u+(z+v)-4*|u-v|)]
  congr 1
  · congr 1
    ring
  · ring

theorem separate (u v f : ℝ) (hs : u+v ≤ 3*|u-v|) :
    |f + max 0 (u+v-3*|u-v|)| +
     (max 0 (u+v-3*|u-v|) - max 0 (u+v-4*|u-v|)) = |f| := by
  rw [max_eq_left (by linarith : u+v-3*|u-v| ≤ 0),
      max_eq_left (by linarith [abs_nonneg (u-v)] : u+v-4*|u-v| ≤ 0)]
  simp

#print axioms deviation
#print axioms full_payment
#print axioms slot
#print axioms remove_scale
#print axioms same_band
#print axioms separate
end CommonFaces
