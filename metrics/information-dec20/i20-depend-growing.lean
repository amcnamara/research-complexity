import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PolynomialMenu
open Finset

/-- Componentwise errors are summed before charging the shifted output
failures. F is the true-law tail, A its domination factor. -/
theorem aggregate {I : Type} [Fintype I] (p q : I → ℝ) (u e v A F : ℝ)
    (low : ∀ i, p i ≤ u) (transfer : ∀ i, q i ≤ p i + e)
    (budget : (Fintype.card I : ℝ) * (u+e) ≤ 3/8)
    (shift : v ≤ 1/8) (cover : 1 ≤ ∑ i, q i + v + A * F) :
    1/2 ≤ A * F := by
  have total : ∑ i, q i ≤ 3/8 := by
    calc
      _ ≤ ∑ _i : I, (u+e) := sum_le_sum fun i _ =>
        (transfer i).trans (add_le_add (low i) le_rfl)
      _ = (Fintype.card I : ℝ) * (u+e) := by rw [sum_const, card_univ,nsmul_eq_mul]
      _ ≤ _ := budget
  linarith

/-- The leading componentwise accumulation after using the threshold
modulus N^(-15) / log(N)^2. Here z bounds the logarithm. -/
theorem accumulation (r N z t d ρ c : ℝ)
    (hn : 0 ≤ N) (hz : 0 ≤ z)
    (density : ρ = t*N^15*z^2)
    (time : r*t^2 ≤ d*z) (hd : 0 ≤ d)
    (count : N^31*z^5 ≤ c*r) :
    r*(N*ρ^2) ≤ d*c*r := by
  rw [density]
  calc
    _ = r*t^2 * (N^31*z^4) := by ring
    _ ≤ d*z * (N^31*z^4) :=
      mul_le_mul_of_nonneg_right time (mul_nonneg (pow_nonneg hn _) (pow_nonneg hz _))
    _ = d*(N^31*z^5) := by ring
    _ ≤ d*(c*r) := mul_le_mul_of_nonneg_left count hd
    _ = _ := by ring

#print axioms aggregate
#print axioms accumulation
end PolynomialMenu
