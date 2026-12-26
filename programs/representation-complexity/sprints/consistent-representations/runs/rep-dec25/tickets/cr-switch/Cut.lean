import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.StrongRankCondition
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A signed suffix test for an optional full-rank link. -/

open Module

namespace SwitchCut

variable {V W : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [AddCommGroup W] [Module ℝ W] [FiniteDimensional ℝ W]

/-- The rank losses may project out just the modes on which the two
    signed comparisons fail, rather than whole relation images. -/
theorem price (A B : V →ₗ[ℝ] W) (D E : V →ₗ[ℝ] V) (h : W → ℝ)
    (neg : ∀ x, D x = 0 → x ≠ 0 → h (A x) < 0)
    (pos : ∀ y, E y = 0 → y ≠ 0 → 0 < h (B y))
    (zero : h 0 = 0) :
    2 * finrank ℝ V ≤ finrank ℝ W + finrank ℝ (LinearMap.range D)
      + finrank ℝ (LinearMap.range E) := by
  classical
  let f : V × V →ₗ[ℝ] W := A.coprod (-B)
  let g : V × V →ₗ[ℝ] (LinearMap.range D × LinearMap.range E) :=
    D.rangeRestrict.prodMap E.rangeRestrict
  have inj : Function.Injective (f.prod g) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    rintro ⟨x,y⟩ he
    have hab : A x = B y := by
      have h0 := congrArg Prod.fst he
      change A x + -(B y) = 0 at h0
      exact sub_eq_zero.mp (by rw [sub_eq_add_neg]; exact h0)
    have hd : D x = 0 := congrArg (fun z => (z.2.1 : V)) he
    have he' : E y = 0 := congrArg (fun z => (z.2.2 : V)) he
    have hx : x = 0 := by
      by_contra hn
      have h1 := neg x hd hn
      rw [hab] at h1
      by_cases hy : y = 0
      · rw [hy, map_zero, zero] at h1
        exact lt_irrefl _ h1
      exact lt_asymm h1 (pos y he' hy)
    have hy : y = 0 := by
      by_contra hn
      have h2 := pos y he' hn
      rw [← hab, hx, map_zero, zero] at h2
      exact lt_irrefl _ h2
    simp [hx, hy]
  have hc := LinearMap.finrank_le_finrank_of_injective inj
  simpa only [Module.finrank_prod, two_mul, add_assoc] using hc

/-- The final readout subtracts four times the first coordinate.
    The probe has relative weight L, the tail has ratio r. -/
theorem readout (x y d r L : ℝ) :
    (x + r*L*d*y) - (x + r*d*y) - 4*r*(L*(x + r*d*y) - (x + r*L*d*y)) =
      r*(L-1)*(d*y-4*x) := by ring

/-- The two nonnegative residuals lie strictly between the two attainable
    extreme rays, even after reserving one quarter of the middle ray. -/
theorem interior (A B C t : ℝ) (ha : 8 ≤ A) (hb : 8 ≤ B)
    (hc : 8 ≤ C) (ht : 1 ≤ t) (hu : t ≤ 2) :
    (11*t < 7*A ∧ 7*A < 11*A*B*t) ∧
    (0 < 3*C-16 ∧ (3*C-16)*t < (7*C-16)*A ∧
      (7*C-16)*A < (3*C-16)*A*B*t) := by
  have hp : 0 < A := by linarith
  have ht' : 8 ≤ B*t := by nlinarith
  have h1 : 0 < 3*C-16 := by linarith
  have h2 : 0 < 7*C-16 := by linarith
  constructor
  · constructor
    · linarith
    · nlinarith only [hp, mul_le_mul_of_nonneg_left ht' hp.le]
  refine ⟨h1, ?_, ?_⟩
  · nlinarith only [hc, mul_le_mul_of_nonneg_left hu h1.le,
      mul_le_mul_of_nonneg_left ha h2.le]
  · have hv : 7*C-16 < (3*C-16)*(B*t) := by
      linarith only [hc, mul_le_mul_of_nonneg_left ht' h1.le]
    nlinarith only [mul_lt_mul_of_pos_right hv hp]

#print axioms price
#print axioms readout
#print axioms interior

end SwitchCut
