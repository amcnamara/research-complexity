import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace CrossingPayments

/-- In one interval the two endpoint evaluations force both weighted
slacks, including when the other components of the lift are degenerate. -/
theorem prices (lo hi v w : ℝ) (width : 0 < w)
    (atLeft : lo*w = max v 0 * w)
    (atRight : hi*w = max (-v) 0 * w) :
    lo = max v 0 ∧ hi = max (-v) 0 := by
  exact ⟨mul_right_cancel₀ width.ne' atLeft, mul_right_cancel₀ width.ne' atRight⟩

/-- With the chosen endpoint in each copy fixed along a projected
crossing, the normalized payment difference is independent of the subsegment. -/
theorem normalize (a c h k g : ℝ) (rise : h < k) :
    ((c + a*k)*g - (c + a*h)*g) / (k-h) = a*g := by
  rw [div_eq_iff (sub_ne_zero.mpr rise.ne')]
  ring

theorem gap (v bit : ℝ) (hv : v ≠ 0) (hb : bit = 0 ∨ bit = 1) :
    0 ≤ max v 0 - v*bit ∧ (max v 0 - (max v 0 - v*bit)) / v = bit := by
  constructor
  · apply sub_nonneg.mpr
    rcases hb with h | h
    · rw [h, mul_zero]
      exact le_max_right _ _
    · rw [h, mul_one]
      exact le_max_left _ _
  · rw [sub_sub_cancel, div_eq_iff hv, mul_comm]

theorem cancel {I : Type} (U : Finset I) (a : I → ℝ) (g : ℝ) :
    (∑ i ∈ U, a i * g) + (-(∑ i ∈ U, a i)) * g = 0 := by
  rw [← sum_mul, neg_mul, add_neg_cancel]

/-- Extract the vector on the retained blocks before or after clipping
negative entries. Other blocks have no hypotheses on their payments. -/
theorem recover {I J : Type} (U : Finset I) (V : Finset J)
    (M : I → J → ℝ) (w v : J → ℝ) (r t : I → ℝ)
    (hw : ∀ i ∈ U, r i = ∑ j ∈ V, M i j * w j)
    (hv : ∀ i ∈ U, t i = ∑ j ∈ V, M i j * v j)
    (pos : ∀ i ∈ U, 0 ≤ r i ∧ 0 ≤ t i)
    (inj : ∀ x y : J → ℝ, (∀ i ∈ U, (∑ j ∈ V, M i j * x j) =
       ∑ j ∈ V, M i j * y j) → ∀ j ∈ V, x j = y j)
    (eq : ∀ i ∈ U, max (r i) 0 = max (t i) 0) :
    ∀ j ∈ V, w j = v j := by
  apply inj
  intro i hi
  have h := eq i hi
  rwa [max_eq_left (pos i hi).1, max_eq_left (pos i hi).2, hw i hi, hv i hi] at h

#print axioms prices
#print axioms normalize
#print axioms gap
#print axioms cancel
#print axioms recover
end CrossingPayments
