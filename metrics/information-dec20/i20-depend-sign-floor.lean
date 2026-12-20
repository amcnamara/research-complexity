import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace FloorSpectrum
open Finset

/-- The off-diagonal quadratic exponential bound at lambda = 1/192. -/
theorem rademacher (T : ℝ) :
    -(T/2)/192 + 48*T/192^2 = -T/768 := by ring

/-- Average principal inverse trace after the minor identities.
t=mass of the b-minors, u=mass of the (b-1)-minors. -/
theorem traceBudget (b c m t u inv : ℝ)
    (c0 : 0 < c) (sm : inv ≤ m*u)
    (tail : m*c*u ≤ b*t) : inv ≤ b*t/c := by
  rw [le_div_iff₀ c0]
  linarith [mul_le_mul_of_nonneg_right sm c0.le]

/-- Extract an index by the weighted average without using singular
submatrices of weight zero. -/
theorem select {I : Type} [Fintype I] (weight value : I → ℝ)
    (a : ℝ) (hw : ∀ i, 0 < weight i) [Nonempty I]
    (bound : ∑ i, weight i * value i ≤ (∑ i, weight i) * a) :
    ∃ i, value i ≤ a := by
  by_contra ht
  have h : ∀ i, a < value i := fun i => lt_of_not_ge fun hh => ht ⟨i,hh⟩
  rw [sum_mul] at bound
  have hs := sum_lt_sum_of_nonempty (s := univ) univ_nonempty
    (fun i _ => mul_lt_mul_of_pos_left (h i) (hw i))
  exact (not_lt.mpr bound) hs

/-- From the spectral scale C/2 and row accuracy to the small ball. -/
theorem smallRadius (s C d b Hsq R : ℝ)
    (hc : 0 < C) (hd : 0 ≤ d)
    (r : C/2 * R ≤ b * Hsq) (size : b ≤ 4*d)
    (h : 0 ≤ Hsq) (level : 64*Hsq ≤ C*s) :
    R ≤ s*d/4 := by
  apply le_of_mul_le_mul_left _ hc
  linarith [mul_le_mul_of_nonneg_right size h,
    mul_le_mul_of_nonneg_right level hd, mul_nonneg hd h]

#print axioms rademacher
#print axioms traceBudget
#print axioms select
#print axioms smallRadius
end FloorSpectrum
