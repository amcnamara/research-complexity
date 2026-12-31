import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UDisjReplacement

noncomputable def pairs (x : ℝ) : ℝ := x * (x - 1) / 2
noncomputable def F (x : ℝ) : ℝ := 1 - x + pairs x

/-- Identity (5), allowing a signed size difference. -/
theorem correction (m E b v l : ℝ) :
    F (b + v - l) - (pairs (m + E) * F b +
      (m + E - 1) * (b - 1) * v + pairs v) =
    (1 - pairs m) * F b + (2 - m) * (b - 1) * v -
      m * E * F b - pairs E * F b - E * (b - 1) * v +
      (2 - b) * l - v * l + pairs l := by
  simp only [F, pairs]
  ring

/-- Pair expansion for 0/1 indicators. -/
theorem summand (b x y : ℝ) (hx : x * x = x) (hy : y * y = y) :
    F (b + x + y) = F b + (b - 1) * (x + y) + x * y := by
  simp only [F, pairs]
  linarith

/-- The coordinatewise minimum after choosing M + Y can be larger than M. -/
theorem residual {ι : Type*} [Fintype ι] (u s M : ι → ℝ)
    (hu : ∀ i, 0 ≤ u i) (hs : ∀ i, M i ≤ s i) (d score e cap : ℝ)
    (identity : d - score = ∑ i, u i * s i)
    (offset : e = ∑ i, u i * M i)
    (requested : d - e ≤ cap) : score ≤ cap := by
  have h : ∑ i, u i * M i ≤ ∑ i, u i * s i :=
    Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (hs i) (hu i))
  linarith

/-- Group tightening in (3) forces a nonnegative translated row. -/
theorem afterTightening {ι : Type*} [Fintype ι] (u z t q : ι → ℝ)
    (hu : ∀ i, 0 ≤ u i) (bound : ∀ i, -t i + q i ≤ z i)
    (offset : ∑ i, u i * t i = 0) :
    0 ≤ ∑ i, u i * z i - ∑ i, u i * q i := by
  have h : ∑ i, u i * (-t i + q i) ≤ ∑ i, u i * z i :=
    Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (bound i) (hu i))
  simp only [mul_add, mul_neg, Finset.sum_add_distrib, Finset.sum_neg_distrib, offset] at h
  linarith

#print axioms correction
#print axioms summand
#print axioms residual
#print axioms afterTightening

end UDisjReplacement
