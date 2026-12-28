import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! The small margin when one receiver is much weaker than all the others. -/
namespace SparseReceiver
open Finset

/-- The product is bracketed by the union bound and a quadratic correction. -/
theorem product {I : Type} (s : Finset I) (u : I → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hu' : ∀ i, u i ≤ 1) :
    1 - ∑ i ∈ s, u i ≤ ∏ i ∈ s, (1-u i) ∧
      ∏ i ∈ s, (1-u i) ≤ 1 - ∑ i ∈ s, u i + (∑ i ∈ s, u i)^2 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [sum_insert ha, prod_insert ha]
    have w := sum_nonneg (s := s) (fun i _ ↦ hu i)
    have p := mul_nonneg (hu a) w
    constructor
    · nlinarith only [p, mul_le_mul_of_nonneg_left ih.1 (sub_nonneg.mpr (hu' a))]
    · nlinarith only [p, sq_nonneg (u a), mul_nonneg (hu a) (sq_nonneg (∑ i ∈ s, u i)),
        mul_le_mul_of_nonneg_left ih.2 (sub_nonneg.mpr (hu' a))]

/-- The bound after conditioning on success of the first receiver.
Here u is the list of marginal failure probabilities of the others, and c the
normalized pair gains with the first. The last premise is the conditional union bound. -/
theorem conditional {I : Type} [Fintype I] (u c : I → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hc : ∀ i, 0 ≤ c i) (small : ∑ i, u i ≤ 1/2)
    (cap : ∀ i, (1-u i)*c i ≤ u i) (t : ℝ)
    (given : 1 - ∑ i, (u i - (1-u i)*c i) ≤ t) :
    (∑ i, c i) - 6*(∑ i, u i)^2 ≤ t / (∏ i, (1-u i)) - 1 := by
  let w := ∑ i, u i
  let d := ∏ i, (1-u i)
  have sub (i : I) : u i ≤ w := single_le_sum (f := u) (fun j _ ↦ hu j) (mem_univ i)
  have ub (i : I) : u i ≤ 1 := by linarith [sub i, show w ≤ 1/2 from small]
  have bounds := product univ u hu ub
  have dl : 1/2 ≤ d := by unfold d; linarith [bounds.1]
  have dh : d ≤ 1 := prod_le_one (fun i _ ↦ sub_nonneg.mpr (ub i))
    (fun i _ ↦ sub_le_self 1 (hu i))
  have cost (i : I) : u i * c i ≤ 2*w*u i := by
    have hi : u i ≤ 1/2 := (sub i).trans small
    have ci : c i ≤ 2*u i := by nlinarith [mul_le_mul_of_nonneg_right hi (hc i), cap i]
    nlinarith [mul_le_mul_of_nonneg_left ci (hu i), mul_le_mul_of_nonneg_right (sub i) (hu i)]
  have sumCost := sum_le_sum (s := univ) fun i _ ↦ cost i
  rw [← mul_sum] at sumCost
  rw [sum_sub_distrib] at given
  simp only [sub_mul, one_mul, sum_sub_distrib] at given
  rw [le_sub_iff_add_le, le_div_iff₀ (show 0 < d by linarith)]
  have h1 := mul_le_mul_of_nonneg_left dh (sum_nonneg (s := univ) (fun i _ ↦ hc i))
  have h2 := mul_le_mul_of_nonneg_left dl (sq_nonneg w)
  change ((∑ i, c i) - 6*w^2 + 1)*d ≤ t
  have du : d ≤ 1-w+w^2 := bounds.2
  nlinarith only [h1, h2, du, sumCost, given]

#print axioms product
#print axioms conditional
end SparseReceiver
