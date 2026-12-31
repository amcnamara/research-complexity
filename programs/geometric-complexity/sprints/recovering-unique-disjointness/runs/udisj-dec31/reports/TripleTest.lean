import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace TripleTest

/-- The mean on hits two and three may be arbitrary and nonnegative.
    The four arguments are the four conditional means, before weighting. -/
theorem contrast (x y z t : ℝ) (hy : 16*y ≤ 9*x)
    (hz : 0 ≤ z) (ht : 0 ≤ t) :
    27*x + 27*y + 9*z + t ≤ 25 * (27*x - 45*y + 9*z + 9*t) := by
  linarith

variable {I T : Type} [Fintype I] [Fintype T]

/-- Transfer retained mass onto a law independent of the chosen triple. -/
theorem mass (x y p : I → ℝ) (keep : I → Prop) [DecidablePred keep]
    (small : ℝ) (hs : (Fintype.card I : ℝ) * small ≤ 1/32)
    (hs0 : 0 ≤ small) (hx : ∑ i, x i = 1) (hy : ∑ i, y i ≤ 1/2)
    (hy0 : ∀ i, 0 ≤ y i)
    (criterion : ∀ i, small ≤ x i → 16*y i ≤ 9*x i → keep i) :
    1/9 - 1/32 - ∑ i, max (x i - p i) 0 ≤ ∑ i, (if keep i then p i else 0) := by
  have aux (i : I) : x i ≤ (if keep i then p i else 0) +
      max (x i - p i) 0 + small + (16/9) * y i := by
    have hp := le_max_left (x i - p i) (0 : ℝ)
    have hn := le_max_right (x i - p i) (0 : ℝ)
    by_cases h : keep i
    · rw [if_pos h]
      linarith [hy0 i]
    · rw [if_neg h]
      by_cases h' : small ≤ x i
      · have hbad : ¬16*y i ≤ 9*x i := fun test => h (criterion i h' test)
        linarith
      · linarith [hy0 i]
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ => aux i
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul, ← Finset.mul_sum, hx] at h
  linarith

/-- Rows of a low-dimensional coefficient matrix cannot all see
    a large correlation with their own bounded-overlap readings. -/
theorem dimension (w z : T → I → ℝ) (C H : ℝ)
    (norm : ∀ t, ∑ i, w t i ^ 2 ≤ C^2)
    (test : ∀ t, 1/25 ≤ ∑ i, w t i * z t i)
    (overlap : ∀ i, ∑ t, z t i ^ 2 ≤ H) :
    (Fintype.card T : ℝ) * (1/25)^2 ≤ C^2 * ((Fintype.card I : ℝ) * H) := by
  have h (t : T) : (1/25 : ℝ)^2 ≤ C^2 * ∑ i, z t i ^ 2 := by
    calc
      _ ≤ (∑ i, w t i * z t i)^2 := pow_le_pow_left₀ (by norm_num) (test t) 2
      _ ≤ (∑ i, w t i ^ 2) * ∑ i, z t i ^ 2 :=
        Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (w t) (z t)
      _ ≤ _ := mul_le_mul_of_nonneg_right (norm t)
        (Finset.sum_nonneg fun i _ => sq_nonneg (z t i))
  have hall := Finset.sum_le_sum (s := Finset.univ) fun t _ => h t
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← Finset.mul_sum,
    Finset.sum_comm] at hall
  have htot := Finset.sum_le_sum (s := Finset.univ) fun i _ => overlap i
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at htot
  exact hall.trans (mul_le_mul_of_nonneg_left htot (sq_nonneg C))

#print axioms contrast
#print axioms mass
#print axioms dimension
end TripleTest
