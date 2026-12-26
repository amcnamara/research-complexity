import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ClippedWalk

/-- Translation by a kernel vector pairs all terms when its sign is negative. -/
theorem pairOff {I : Type*} [Fintype I] (f : I → ℝ) (p : Equiv.Perm I)
    (h : ∀ i, f (p i) = -f i) : ∑ i, f i = 0 := by
  have hp : ∑ i, f (p i) = ∑ i, f i := Equiv.sum_comp p f
  simp_rw [h] at hp
  rw [Finset.sum_neg_distrib] at hp
  linarith

/-- On a rank layer u is the reciprocal of the peak absolute amplitude.
    t is the inverse size of the ambient vector space. -/
theorem layerBound (t u q : ℝ) (ht : 0 ≤ t) (hu : t ≤ u)
    (hb : u ≤ 1) (hs : t < 1) (hq : q*(1-t) = u-t) :
    q^2 ≤ u^2 := by
  have hn : 0 ≤ q := by
    by_contra! h
    have : q*(1-t) < 0 := mul_neg_of_neg_of_pos h (by linarith)
    linarith
  have hl : q ≤ u := by
    apply le_of_mul_le_mul_right _ (show 0 < 1-t by linarith)
    linarith only [hq, mul_nonneg ht (sub_nonneg.mpr hb)]
  nlinarith

/-- Linear combinations of geometric moments cancel layer polynomials. -/
theorem cancel {I J : Type*} [Fintype I] [Fintype J] (w : I → ℝ)
    (basis : J → I → ℝ) (a : J → ℝ)
    (hw : ∀ j, ∑ i, w i * basis j i = 0) :
    ∑ i, w i * (∑ j, a j * basis j i) = 0 := by
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro j _
  simp_rw [← mul_assoc, mul_comm (w _) (a j), mul_assoc, ← Finset.mul_sum, hw j,
    mul_zero]

/-- A simultaneous conditioned draw for the rank reduction.
    Average the gap less a penalty for large second moments. -/
theorem select {I : Type*} [Fintype I]
    (p d e : I → ℝ) (hp : ∀ i, 0 ≤ p i) (hn : ∑ i, p i = 1)
    (hd : ∀ i, d i ≤ 1) (he : ∀ i, 0 ≤ e i)
    (hm : ∑ i, p i * e i ≤ 2)
    (hg : 0.50 < ∑ i, p i * d i) :
    ∃ i, 0.30 < d i ∧ e i ≤ 10 := by
  by_contra! h
  have hpoint : ∀ i, d i ≤ 0.30 + 0.10 * e i := by
    intro i
    by_cases b : 0.30 < d i
    · linarith [h i b, hd i]
    · linarith [he i]
  have hl := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => mul_le_mul_of_nonneg_left (hpoint i) (hp i))
  simp_rw [mul_add, ← mul_assoc, mul_comm (p _) (0.10 : ℝ), mul_assoc,
    Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.mul_sum, hn] at hl
  linarith

#print axioms pairOff
#print axioms layerBound
#print axioms cancel
#print axioms select
end ClippedWalk
