import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalQuery

open Finset

/-- Variance bound from the covariance matrix rows, including their diagonals. -/
theorem overlap {ι : Type*} (s : Finset ι) (M : ι → ι → ℝ)
    (meet : ι → Finset ι) (c b : ℝ) (hc : 0 ≤ c)
    (sub : ∀ i ∈ s, meet i ⊆ s)
    (zero : ∀ i ∈ s, ∀ j ∈ s, j ∉ meet i → M i j = 0)
    (bound : ∀ i ∈ s, ∀ j ∈ meet i, M i j ≤ c)
    (deg : ∀ i ∈ s, ((meet i).card : ℝ) ≤ b) :
    (∑ i ∈ s, ∑ j ∈ s, M i j) ≤ (s.card : ℝ) * (b*c) := by
  calc
    _ ≤ ∑ _i ∈ s, b*c := by
      apply sum_le_sum
      intro i hi
      rw [← sum_subset (sub i hi) (fun j hj h => zero i hi j hj h)]
      calc
        _ ≤ ∑ _j ∈ meet i, c := sum_le_sum (bound i hi)
        _ = ((meet i).card : ℝ)*c := by rw [sum_const, nsmul_eq_mul]
        _ ≤ _ := mul_le_mul_of_nonneg_right (deg i hi) hc
    _ = _ := by rw [sum_const, nsmul_eq_mul]

/-- Comparing shifted counts after the two sample estimates. -/
theorem shift (old new audit exact est v v' : ℝ)
    (total : exact = new - old)
    (clip : (audit - v)^2 ≤ (v' - v)^2) :
    ((new - est - audit) - (old - v))^2 ≤ 2*(exact - est)^2 + 2*(v' - v)^2 := by
  subst exact
  nlinarith [sq_nonneg ((new-old-est)+(audit-v))]

#print axioms overlap
#print axioms shift
end LocalQuery
