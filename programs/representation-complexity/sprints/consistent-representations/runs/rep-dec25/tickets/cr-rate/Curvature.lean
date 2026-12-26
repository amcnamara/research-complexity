import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Curvature
open Finset

/-- Conditional variance lower bound. The centered pair part d of a score
    is orthogonal to every local correction h, constants included. -/
theorem residual {X : Type} [Fintype X] (p d h : X → ℝ)
    (hp : ∀ x, 0 ≤ p x) (orth : ∑ x, p x * d x * h x = 0) :
    ∑ x, p x * d x ^ 2 ≤ ∑ x, p x * (d x + h x) ^ 2 := by
  have hn : 0 ≤ ∑ x, p x * h x ^ 2 :=
    sum_nonneg fun x _ => mul_nonneg (hp x) (sq_nonneg _)
  have hi : (∑ x, p x * (d x + h x) ^ 2) =
      (∑ x, p x * d x ^ 2) + 2 * (∑ x, p x * d x * h x) + (∑ x, p x * h x ^ 2) := by
    simp only [mul_sum, ← sum_add_distrib]
    exact sum_congr rfl fun _ _ => by ring
  rw [hi, orth]
  linarith

/-- For an interpolation score f+h with zero derivative of every local
    marginal, including the local correction h in the covariance is free. -/
theorem curvature {X : Type} [Fintype X] (p f h : X → ℝ)
    (orth : ∑ x, p x * (f x + h x) * h x = 0) :
    ∑ x, p x * (f x + h x) * f x = ∑ x, p x * (f x + h x)^2 := by
  calc
    _ = (∑ x, p x * (f x + h x) * f x) + ∑ x, p x * (f x + h x) * h x :=
      by rw [orth, add_zero]
    _ = _ := by rw [← sum_add_distrib]; exact sum_congr rfl fun _ _ => by ring

private theorem step (x t : ℝ) (ht : t ≤ 1) :
    t - (1 - min 1 x) ≤ t * min 1 x := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr ht)
    (sub_nonneg.mpr (min_le_left (1:ℝ) x))]

/-- The four conditional atom probabilities can be arbitrarily dependent.
    Apply to the probabilities divided by their means. -/
theorem four (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    1 - (1-min 1 a) - (1-min 1 b) - (1-min 1 c) - (1-min 1 d) ≤ a*b*c*d := by
  have h1 := le_min (zero_le_one' ℝ) hb
  have h2 := le_min (zero_le_one' ℝ) hc
  have h3 := le_min (zero_le_one' ℝ) hd
  have h4 := mul_le_one₀ (min_le_left (1:ℝ) a) h1 (min_le_left (1:ℝ) b)
  have h5 := mul_le_one₀ h4 h2 (min_le_left (1:ℝ) c)
  have s1 := step b _ (min_le_left (1:ℝ) a)
  have s2 := step c _ h4
  have s3 := step d _ h5
  have p1 := mul_le_mul (min_le_right (1:ℝ) a) (min_le_right (1:ℝ) b) h1 ha
  have p2 := mul_le_mul p1 (min_le_right (1:ℝ) c) h2 (mul_nonneg ha hb)
  have p3 := mul_le_mul p2 (min_le_right (1:ℝ) d) h3 (mul_nonneg (mul_nonneg ha hb) hc)
  linarith only [s1, s2, s3, p3]

#print axioms residual
#print axioms curvature
#print axioms four
end Curvature
