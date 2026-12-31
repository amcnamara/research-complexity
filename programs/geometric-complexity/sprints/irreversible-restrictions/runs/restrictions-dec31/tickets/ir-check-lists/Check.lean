import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace ListReview

variable {J : Type*}

/-- The base is separate from the probes. A set of weight one missing
each probe forces negative mass at least 1 / (card S - 1). -/
theorem negativeMass (S : Finset J) (hS : S.Nonempty) (w : J → ℝ) (b : ℝ)
    (unit : b + ∑ j ∈ S, w j = 1)
    (miss : ∀ j ∈ S, ∃ T : Finset J, T ⊆ S ∧ j ∉ T ∧ (∑ k ∈ T, w k) = 1) :
    1 ≤ ((S.card : ℝ) - 1) * (max (-b) 0 + ∑ j ∈ S, max (-(w j)) 0) := by
  classical
  let P := ∑ j ∈ S, max (w j) 0
  have bound : ∀ j ∈ S, max (w j) 0 + 1 ≤ P := by
    intro j hj
    obtain ⟨T, sub, out, one⟩ := miss j hj
    have incl : insert j T ⊆ S := insert_subset hj sub
    have step := sum_le_sum_of_subset_of_nonneg (f := fun k => max (w k) 0)
      incl (fun _ _ _ => le_max_right _ _)
    rw [sum_insert out] at step
    rw [← one]
    exact le_trans (add_le_add_left (sum_le_sum fun k _ => le_max_left (w k) 0) _) step
  have total := sum_le_sum bound
  rw [sum_add_distrib, sum_const, sum_const, nsmul_eq_mul, nsmul_eq_mul] at total
  change P + (S.card : ℝ) * 1 ≤ (S.card : ℝ) * P at total
  have parts : P = (∑ j ∈ S, w j) + ∑ j ∈ S, max (-(w j)) 0 := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro j _
    rcases le_total (w j) 0 with h | h
    · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h), add_neg_cancel]
    · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), add_zero]
  have pos : 0 ≤ (S.card : ℝ) - 1 := by
    have hc : 1 ≤ S.card := card_pos.mpr hS
    exact sub_nonneg.mpr (by exact_mod_cast hc)
  have upper : P ≤ 1 + (max (-b) 0 + ∑ j ∈ S, max (-(w j)) 0) := by
    linarith only [parts, unit, le_max_left (-b) (0 : ℝ)]
  linarith only [total, mul_le_mul_of_nonneg_left upper pos]

/-- Scalar discrepancy by a single backward weight per physical comparison.
Local denotes target minus computed activation, after subtracting the
signed secant times its input change. Acyclicity supplies the adjoint. -/
theorem adjoint (S : Finset J) (A : J → J → ℝ) (c slope diff resid v : J → ℝ)
    (localErr : ∀ i ∈ S, resid i = diff i - slope i * ∑ j ∈ S, A i j * diff j)
    (back : ∀ j ∈ S, c j = v j - ∑ i ∈ S, v i * slope i * A i j) :
    (∑ i ∈ S, v i * resid i) = ∑ j ∈ S, c j * diff j := by
  calc
    _ = ∑ i ∈ S, (v i * diff i - ∑ j ∈ S, v i * slope i * A i j * diff j) := by
      apply sum_congr rfl
      intro i hi
      rw [localErr i hi, mul_sub, ← mul_assoc, mul_sum]
      congr 1
      exact sum_congr rfl fun j _ => by ring
    _ = _ := by
      rw [sum_sub_distrib, sum_comm (s := S) (t := S), ← sum_sub_distrib]
      apply sum_congr rfl
      intro j hj
      rw [back j hj, sub_mul, sum_mul]

#print axioms negativeMass
#print axioms adjoint

end ListReview
