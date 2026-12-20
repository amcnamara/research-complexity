import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountSmoothing
open Finset

/-- a,b are the two shifted tables and f is their density difference
relative to the multinomial with one extra draw. -/
theorem adjacent {I : Type*} [Fintype I] (p a b f : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1)
    (diff : ∀ i, a i - b i = p i * f i) :
    (∑ i, |a i - b i|)^2 ≤ ∑ i, p i * (f i)^2 := by
  let m := ∑ i, |a i - b i|
  have term (i : I) : 2*m*|a i-b i| ≤ p i*(f i)^2 + m^2*p i := by
    have e := mul_nonneg (hp i) (sq_nonneg (|f i|-m))
    rw [diff, abs_mul, abs_of_nonneg (hp i)]
    have eq : p i * |f i|^2 = p i * (f i)^2 := by rw [sq_abs]
    linarith only [e, eq]
  have agg := sum_le_sum (s := univ) fun i _ => term i
  rw [← mul_sum, sum_add_distrib, ← mul_sum, total] at agg
  dsimp [m] at agg
  linarith

#print axioms adjacent
end CountSmoothing
