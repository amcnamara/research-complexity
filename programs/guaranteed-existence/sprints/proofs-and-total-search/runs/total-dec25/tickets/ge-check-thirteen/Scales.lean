import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! The loss when no set of marks is eligible for a tuple having a unit size.
x is the list of sizes, sorted in descending order, indexed from zero. -/

namespace MissingInsertion
open Finset

theorem triangular (k : ℕ) : ∑ r ∈ range k, (k-r) = k*(k+1)/2 := by
  calc
    _ = ∑ r ∈ range k, ((k-1-r)+1) := by
      refine sum_congr rfl fun r hr => ?_
      have := mem_range.mp hr
      omega
    _ = ∑ r ∈ range k, (r+1) := sum_range_reflect (fun i => i+1) k
    _ = ∑ r ∈ range (k+1), r := by
      rw [sum_range_succ' (fun i => i) k, add_zero]
    _ = _ := by rw [sum_range_id, Nat.add_sub_cancel, Nat.mul_comm]

variable {i k : ℕ} (x : ℕ → ℝ)

theorem allScales (hk : k ≤ i) (pos : ∀ j, 1 ≤ x j)
    (desc : ∀ r j, r ≤ j → j < i → x j ≤ x r)
    (miss : ∀ r < k, (2:ℝ)^(k-r) < ∑ j ∈ Ico r i, x j) :
    (2:ℝ)^(k*(k+1)/2) ≤ (i:ℝ)^k * ∏ j ∈ range i, x j := by
  have nonneg : ∀ j, 0 ≤ x j := fun j => zero_le_one.trans (pos j)
  have bound : ∀ r ∈ range k, (2:ℝ)^(k-r) ≤ i * x r := by
    intro r hr
    refine (miss r (mem_range.mp hr)).le.trans ?_
    calc
      _ ≤ ∑ _j ∈ Ico r i, x r :=
        sum_le_sum (fun j hj => desc r j (mem_Ico.mp hj).1 (mem_Ico.mp hj).2)
      _ ≤ _ := by
        rw [sum_const, Nat.card_Ico, nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right (by exact_mod_cast Nat.sub_le i r) (nonneg r)
  have inc : Monotone (fun n => ∏ j ∈ range n, x j) := by
    apply monotone_nat_of_le_succ
    intro n
    rw [prod_range_succ]
    exact le_mul_of_one_le_right (prod_nonneg fun j _ => nonneg j) (pos n)
  calc
    _ = ∏ r ∈ range k, (2:ℝ)^(k-r) := by
      rw [prod_pow_eq_pow_sum, triangular]
    _ ≤ ∏ r ∈ range k, (i:ℝ)*x r := prod_le_prod (fun _ _ => by positivity) bound
    _ ≤ _ := by
      rw [prod_mul_distrib, prod_const, card_range]
      exact mul_le_mul_of_nonneg_left (inc hk) (by positivity)

theorem error (hk : k ≤ i) (pos : ∀ j, 1 ≤ x j)
    (desc : ∀ r j, r ≤ j → j < i → x j ≤ x r)
    (miss : ∀ r < k, (2:ℝ)^(k-r) < ∑ j ∈ Ico r i, x j)
    (e : ℝ) (merged : |e| * (∏ j ∈ range i, x j) ≤ 2^i) :
    |e| ≤ (2:ℝ)^i * (i:ℝ)^k / 2^(k*(k+1)/2) := by
  rw [le_div_iff₀ (by positivity)]
  calc
    _ ≤ |e| * ((i:ℝ)^k * ∏ j ∈ range i, x j) :=
      mul_le_mul_of_nonneg_left (allScales x hk pos desc miss) (abs_nonneg e)
    _ = |e| * (∏ j ∈ range i, x j) * (i:ℝ)^k := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right merged (by positivity)

#print axioms triangular
#print axioms allScales
#print axioms error

end MissingInsertion
