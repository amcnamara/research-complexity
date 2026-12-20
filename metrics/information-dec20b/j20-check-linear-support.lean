import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LinearCheck
open Finset

/-- A projected class has its own mass, but the smaller exponent
is summed under the unmodified distribution. -/
theorem classStep {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    (B : ℝ) (h : ∑ i ∈ s, (b i)^2 ≤ B) :
    (∑ i ∈ s, a i*b i)^2 ≤ (∑ i ∈ s, (a i)^2) * B := by
  exact (sum_mul_sq_le_sq_mul_sq s a b).trans
    (mul_le_mul_of_nonneg_left h (sum_nonneg fun _ _ => sq_nonneg _))

/-- Dyadic parameter propagation for the log-sum test. -/
theorem entropy (k H D L : ℝ) (hk : 0 < k)
    (h : H - (1-1/k)*(H+D) ≤ L/k) :
    H ≤ L + (k-1)*D := by
  have he := mul_le_mul_of_nonneg_left h hk.le
  have hi : k*(1/k) = 1 := mul_one_div_cancel (ne_of_gt hk)
  rw [mul_div_cancel₀ _ hk.ne'] at he
  nlinarith [congrArg (fun x => x*(H+D)) hi]

/-- Exact denominator at the length-ten failure. -/
theorem ten : (512:ℕ)^2 > 252*1024 := by decide

#print axioms classStep
#print axioms entropy
#print axioms ten
end LinearCheck
