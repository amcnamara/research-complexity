import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ThinReview
open Finset

/-- Given the decoder fiber, g is the successful mass at a state and
c counts correct balanced guesses there only on success. The sole-error
events are disjoint and each pays for its own coordinate. -/
theorem onlyOne {ι Ω : Type*} (s : Finset Ω) (q : Finset ι)
    (p g : Ω → ℝ) (c e : ι → Ω → ℝ) (d : ℝ)
    (mass : ∑ x ∈ s, p x = 1)
    (many : ∀ x ∈ s, d * g x ≤ ∑ i ∈ q, c i x)
    (odds : ∀ i ∈ q, ∑ x ∈ s, c i x ≤ 3 * ∑ x ∈ s, e i x)
    (unique : ∀ x ∈ s, ∑ i ∈ q, e i x ≤ p x - g x) :
    (d + 3) * ∑ x ∈ s, g x ≤ 3 := by
  have h : d * ∑ x ∈ s, g x ≤ 3 * (1 - ∑ x ∈ s, g x) := by
    calc
      _ = ∑ x ∈ s, d * g x := mul_sum _ _ _
      _ ≤ ∑ x ∈ s, ∑ i ∈ q, c i x := sum_le_sum many
      _ = ∑ i ∈ q, ∑ x ∈ s, c i x := sum_comm
      _ ≤ ∑ i ∈ q, 3 * ∑ x ∈ s, e i x := sum_le_sum odds
      _ = 3 * ∑ x ∈ s, ∑ i ∈ q, e i x := by rw [← mul_sum, sum_comm]
      _ ≤ 3 * ∑ x ∈ s, (p x - g x) :=
        mul_le_mul_of_nonneg_left (sum_le_sum unique) (by norm_num)
      _ = _ := by rw [sum_sub_distrib, mass]
  linarith

/-- Each selected biased independent row costs a fixed amount of
conditional entropy deficit. h bounds entropy in the extended basis. -/
theorem listCost {ι : Type*} (s : Finset ι) (b : ι → ℝ) (n h δ : ℝ)
    (r : n / 2 ≤ (s.card : ℝ)) (hd : 0 ≤ δ)
    (hbit : ∀ i ∈ s, b i ≤ 1 - δ)
    (hb : h ≤ (∑ i ∈ s, b i) + (n - (s.card : ℝ))) :
    (n / 2) * δ ≤ n - h := by
  have hs : ∑ i ∈ s, b i ≤ (s.card : ℝ) * (1 - δ) := by
    simpa only [sum_const, nsmul_eq_mul] using sum_le_sum hbit
  linarith [mul_le_mul_of_nonneg_right r hd]

#print axioms onlyOne
#print axioms listCost
end ThinReview
