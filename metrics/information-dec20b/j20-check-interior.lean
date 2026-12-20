import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExchangeCheck

/-- A chain of mergers computes the nonsingleton generator coordinatewise. -/
theorem chain (f g : ℕ → ℤ) (b : ℤ) (k : ℕ) :
    (∑ i ∈ Finset.range k, (f (i+1) + b - f i - g i)) =
    f k - f 0 + k*b - ∑ i ∈ Finset.range k, g i := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, ih]
    push_cast
    ring

/-- Even moves demanding an intermediate letter fit this per-letter stock. -/
theorem stock {ι : Type*} (s : Finset ι) (v : ι → ℕ)
    (d n : ℕ) (h : ∀ i ∈ s, v i ≤ 1)
    (hc : s.card ≤ 2*(d-1)*n) : (∑ i ∈ s, v i) ≤ 2*d*n := by
  have he : (∑ i ∈ s, v i) ≤ ∑ _i ∈ s, 1 := Finset.sum_le_sum h
  simp only [Finset.sum_const, smul_eq_mul, mul_one] at he
  exact le_trans he (le_trans hc (Nat.mul_le_mul_right n
    (Nat.mul_le_mul_left 2 (Nat.sub_le d 1))))

/-- Independent choices for two disjoint exchanges can drop off-diagonal covariance. -/
theorem covariance (a b : ℝ) :
    (a+b)^2/4 - (a^2+b^2)/4 = a*b/2 := by
  ring

#print axioms chain
#print axioms stock
#print axioms covariance
end ExchangeCheck
