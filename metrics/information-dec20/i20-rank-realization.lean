import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace FitVariation
open Finset

/-- Local upper certificates propagate to all suffix tests. -/
theorem sound {ι : Type*} [Fintype ι] (X : Type*) (M : ι → X → X)
    (terminal : X → ℝ) (f g : ℕ → X → ℝ)
    (start : ∀ x, f 0 x = |terminal x|)
    (endBound : ∀ x, |terminal x| ≤ g 0 x)
    (expand : ∀ n x, f (n+1) x = ∑ i, f n (M i x))
    (cert : ∀ n x, ∑ i, g n (M i x) ≤ g (n+1) x) :
    ∀ n x, f n x ≤ g n x := by
  intro n
  induction n with
  | zero => intro x; rw [start]; exact endBound x
  | succ n ih =>
    intro x
    rw [expand]
    exact le_trans (sum_le_sum fun i _ => ih (M i x)) (cert n x)

/-- Inflating by one factor per site converts one-sided approximations
of exact suffix norms into valid local upper certificates. -/
theorem rescale {ι : Type*} [Fintype ι] (a h p : ℝ) (n : ℕ)
    (f g : ι → ℝ) (ha : 0 ≤ a) (hp : h ≤ p)
    (recursion : ∑ i, f i = h) (upper : ∀ i, g i ≤ a * f i) :
    (∑ i, a^n * g i) ≤ a^(n+1) * p := by
  calc
    _ ≤ ∑ i, a^n * (a * f i) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (upper i) (pow_nonneg ha n)
    _ = a^(n+1) * h := by rw [← mul_sum, ← mul_sum, recursion, pow_succ, mul_assoc]
    _ ≤ _ := mul_le_mul_of_nonneg_left hp (pow_nonneg ha _)

/-- A strict cap at every vertex cannot reach the required slope. -/
theorem cap {ι : Type*} [Fintype ι] (a c : ι → ℝ) (budget level : ℝ)
    (hl : 0 ≤ level) (cost : ∑ i, |a i| ≤ budget)
    (small : ∀ i, |c i| ≤ level) :
    |∑ i, a i * c i| ≤ budget * level := by
  apply le_trans (abs_sum_le_sum_abs _ _)
  apply le_trans _ (mul_le_mul_of_nonneg_right cost hl)
  rw [sum_mul]
  apply sum_le_sum
  intro i _
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (small i) (abs_nonneg _)

#print axioms sound
#print axioms rescale
#print axioms cap
end FitVariation
