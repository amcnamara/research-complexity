import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderedBands
open Finset

variable {I Ω : Type*} [Fintype Ω]

/-- High orthogonality leaves only terms with many error factors.
    z already denotes the signed expectation of each expansion term. -/
theorem tensor (k : ℕ) (s : Finset I) (z : Finset I → ℝ)
    (size : s.card = k)
    (small : ∀ t ∈ s.powerset, 2*t.card < k → z t = 0)
    (bound : ∀ t ∈ s.powerset, |z t| ≤ (1/64:ℝ)^t.card) :
    |∑ t ∈ s.powerset, z t| ≤ (1/4:ℝ)^k := by
  apply le_trans (abs_sum_le_sum_abs _ _)
  have each (t : Finset I) (ht : t ∈ s.powerset) :
      |z t| ≤ (1/8:ℝ)^k := by
    by_cases h : 2*t.card < k
    · rw [small t ht h, abs_zero]
      exact pow_nonneg (by norm_num) _
    apply le_trans (bound t ht)
    rw [show (1/64:ℝ) = (1/8:ℝ)^2 by norm_num, ← pow_mul]
    exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (le_of_not_gt h)
  apply le_trans (sum_le_sum each)
  rw [sum_const, card_powerset, size, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat,
      ← mul_pow]
  norm_num

/-- Simultaneous prediction: correlation bounds for every product are
    sufficient even if the individual predictions use the entire sample. -/
theorem success [Fintype I] (w : Ω → ℝ) (p : Ω → I → ℝ) (cost : Ω → ℝ)
    (pw : ∀ x, 0 ≤ w x)
    (corr : ∀ s : Finset I, |∑ x, w x * ∏ i ∈ s, p x i| ≤ (1/4:ℝ)^s.card)
    (lower : ∀ x, cost x * (7/4:ℝ)^(Fintype.card I) ≤ ∏ i, (1 + p x i)) :
    (∑ x, w x * cost x) * (7/4:ℝ)^(Fintype.card I) ≤ (5/4:ℝ)^(Fintype.card I) := by
  rw [sum_mul]
  simp_rw [mul_assoc]
  apply le_trans (sum_le_sum (s := univ)
    (fun x _ => mul_le_mul_of_nonneg_left (lower x) (pw x)))
  simp_rw [prod_one_add, mul_sum]
  rw [sum_comm]
  apply le_trans (sum_le_sum (fun s _ => (le_abs_self _).trans (corr s)))
  have const := prod_one_add (f := fun _ => (1/4:ℝ)) (univ : Finset I)
  simp only [prod_const, card_univ] at const
  rw [← const]
  norm_num

#print axioms tensor
#print axioms success
end OrderedBands
