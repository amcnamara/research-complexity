import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace FixedFields

/-- If a corner at the later parameter has a near tie, its zero-bit
    maximum is positive. Its active slope is then at most -1. -/
theorem one_bad_point (a b c d step η : ℝ)
    (far : 2 * η ≤ step) (hb : b - a > -η)
    (hd : d - c < η) (positive : 2 * η ≤ max c d)
    (hη : 0 < η) (down : 0 < c → c + step ≤ a) (up : b ≤ d) :
    False := by
  have hc : 0 < c := by
    rcases le_total c d with h | h
    · rw [max_eq_right h] at positive
      linarith
    · rw [max_eq_left h] at positive
      linarith
  linarith [down hc]

/-- The three-point difference vanishes once the two best levels
    are at distance at least the step, even at equality. -/
theorem hinge_off (a b η : ℝ) (hη : 0 ≤ η) (gap : η ≤ |b-a|) :
    max a (b+η) + max a (b-η) - 2 * max a b = 0 := by
  rcases le_total a b with h | h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)] at gap
    rw [max_eq_right (by linarith : a ≤ b+η),
        max_eq_right (by linarith : a ≤ b-η), max_eq_right h]
    ring
  · rw [abs_of_nonpos (sub_nonpos.mpr h)] at gap
    rw [max_eq_left (by linarith : b+η ≤ a),
        max_eq_left (by linarith : b-η ≤ a), max_eq_left h]
    ring

/-- Pair corners by toggling one kernel shift. Each function can
    use a different pairing, including when test points coincide. -/
theorem vanish {I J : Type} [Fintype I] [Fintype J]
    (s : I → ℝ) (f : J → I → ℝ) (flip : J → Equiv.Perm I)
    (hs : ∀ j i, s (flip j i) = -s i)
    (hf : ∀ j i, f j (flip j i) = f j i) :
    ∑ i, s i * (∑ j, f j i) = 0 := by
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero ?_
  intro j _
  have h := Equiv.sum_comp (flip j) (fun i => s i * f j i)
  simp only [hs, hf, neg_mul, Finset.sum_neg_distrib] at h
  linarith

/-- Uniform absolute error at the three samples per corner. -/
theorem gap_bound {I : Type} [Fintype I] (s trueGap approxGap : I → ℝ)
    (E η : ℝ)
    (test : ∑ i, s i * trueGap i = η)
    (cancel : ∑ i, s i * approxGap i = 0)
    (err : ∀ i, s i * (trueGap i - approxGap i) ≤ 4 * E) :
    η ≤ (Fintype.card I : ℝ) * (4 * E) := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => err i)
  simp only [mul_sub, Finset.sum_sub_distrib, test, cancel, sub_zero,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at h
  exact h

#print axioms one_bad_point
#print axioms hinge_off
#print axioms vanish
#print axioms gap_bound
end FixedFields
