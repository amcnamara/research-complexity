import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.Field.Power
import Mathlib.Tactic.NormNum

/- Finite bounds for the literal syntax and the adaptive precision allocation. -/
namespace PointTail
open Finset

def z : ℚ := 64/125

theorem grammar :
    z^3 * (1+z+z^2) / (1-z)^2 < 1 ∧
    z^3 / (1-z)^2 < 1 ∧ 2 < (2*z)^30 := by
  norm_num [z]

-- After multiplying clipping by 2^(-k) the coefficient is 2^(-max(k,T)).
theorem price (k T : ℕ) :
    (2*z)^T / 2^(max k T) ≤ z^k := by
  have h0 : 0 ≤ z := by norm_num [z]
  have h1 : z ≤ 1 := by norm_num [z]
  have hm : 1 ≤ 2*z := by norm_num [z]
  apply (div_le_iff₀ (pow_pos (by norm_num : (0:ℚ) < 2) _)).mpr
  calc
    _ ≤ (2*z)^(max k T) := pow_le_pow_right₀ hm (le_max_right _ _)
    _ = z^(max k T) * 2^(max k T) := by rw [mul_pow, mul_comm]
    _ ≤ z^k * 2^(max k T) :=
      mul_le_mul_of_nonneg_right (pow_le_pow_of_le_one h0 h1 (le_max_left k T))
        (pow_nonneg (by norm_num) _)

-- The index type can enumerate actual spellings, including identical behavior.
theorem charge {ι : Type} (s : Finset ι) (len : ι → ℕ) (cost : ι → ℚ)
    (nc : ∀ i ∈ s, 0 ≤ cost i) (T : ℕ) :
    (2*z)^T * (∑ i ∈ s, cost i / 2^(max (len i) T)) ≤
      ∑ i ∈ s, cost i * z^(len i) := by
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  rw [← mul_div_assoc, mul_comm _ (cost i), mul_div_assoc]
  exact mul_le_mul_of_nonneg_left (price _ _) (nc i hi)

-- Floor effects, in units of 1/16 of the savings scale.
theorem adaptive {U n T k : ℕ} (low : 15*n < 16*(T+1)) (hi : 16*T ≤ 15*n)
    (fit : k ≤ T) (res : 31*n < 32*(U+1)) :
    k + (T-k+2) = T+2 ∧ 32*(T+2)+n ≤ 32*U+96 ∧
      30*n < 32*(T+1) := by omega

#print axioms grammar
#print axioms price
#print axioms charge
#print axioms adaptive
end PointTail
