import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FreeOrderCheck
open Finset

/-- A conditional square-affinity bound retains the target marginal.
    The competitor is allowed arbitrary changes, including zeros. -/
theorem condition {I : Type*} (s : Finset I) (p q a : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) (hs : ∑ i ∈ s, q i = 1) :
    (∑ i ∈ s, Real.sqrt (p i) * a i * Real.sqrt (q i))^2 ≤
      ∑ i ∈ s, p i * (a i)^2 := by
  have h := sum_mul_sq_le_sq_mul_sq s (fun i => Real.sqrt (p i) * a i)
    (fun i => Real.sqrt (q i))
  simpa only [mul_pow, Real.sq_sqrt (hp _), Real.sq_sqrt (hq _), hs, mul_one] using h

/-- Diagonal masses are bounded using the column-space leverage h
    and the unrestricted terminal column masses q. -/
theorem diagonal {I : Type*} (s : Finset I) (h q a : I → ℝ) (d : ℝ)
    (hh : ∀ i, 0 ≤ h i) (hq : ∀ i, 0 ≤ q i)
    (ha : ∀ i, 0 ≤ a i) (he : ∀ i, a i ^ 2 ≤ h i * q i)
    (hd : ∑ i ∈ s, h i ≤ d) (hs : ∑ i ∈ s, q i = 1) :
    (∑ i ∈ s, a i)^2 ≤ d := by
  have ht : ∑ i ∈ s, a i ≤ ∑ i ∈ s, Real.sqrt (h i) * Real.sqrt (q i) := by
    apply sum_le_sum
    intro i _
    rw [← Real.sqrt_mul (hh i)]
    exact Real.le_sqrt_of_sq_le (he i)
  have hu := sum_mul_sq_le_sq_mul_sq s (fun i => Real.sqrt (h i))
    (fun i => Real.sqrt (q i))
  simp only [Real.sq_sqrt (hh _), Real.sq_sqrt (hq _), hs, mul_one] at hu
  have hv : 0 ≤ ∑ i ∈ s, a i := sum_nonneg fun i _ => ha i
  exact (pow_le_pow_left₀ hv ht 2).trans (hu.trans hd)

#print axioms condition
#print axioms diagonal
end FreeOrderCheck
