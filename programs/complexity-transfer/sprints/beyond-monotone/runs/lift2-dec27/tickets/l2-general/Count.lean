import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/-! Accounting on a sequence of correlated row restrictions.
All costs are measured in integers. A wide step spends fresh edges.
A narrow step either saves a dimension or loses an old dimension. -/
namespace PathBudget
open Finset

theorem survives_or_costs (add survived lost repairs : ℕ)
    (h : add = 1) (spent : repairs ≤ lost + add - survived)
    (repair : survived = 0 → 2 ≤ repairs) :
    1 ≤ survived + lost := by omega

theorem complete (R B E g m H : ℕ) (dim lost saved wide cost drop : ℕ → ℕ)
    (hg : 0 < g) (start : dim 0 = 0)
    (recurrence : ∀ i < R, dim (i+1) + lost i = dim i + saved i)
    (marks : (∑ i ∈ range R, lost i) + dim R ≤ B)
    (progress : ∀ i < R, 1 ≤ saved i + lost i + wide i)
    (edge : ∀ i < R, g * wide i ≤ drop i)
    (budget : (∑ i ∈ range R, drop i) ≤ E)
    (price : ∀ i < R, cost i ≤ H + 1 + lost i)
    (stop : m ≤ ∑ i ∈ range R, cost i) :
    R ≤ 2*B + E/g ∧ m ≤ (H+2)*(2*B + E/g) := by
  have balance : ∀ k ≤ R, dim k + (∑ i ∈ range k, lost i) = ∑ i ∈ range k, saved i := by
    intro k
    induction k with
    | zero => simp [start]
    | succ k ih =>
      intro hk
      rw [sum_range_succ, sum_range_succ]
      have step := recurrence k hk
      have prev := ih (by omega)
      omega
  have paid : g * (∑ i ∈ range R, wide i) ≤ E := by
    rw [mul_sum]
    exact (sum_le_sum (fun i hi => edge i (mem_range.mp hi))).trans budget
  have W : (∑ i ∈ range R, wide i) ≤ E/g :=
    (Nat.le_div_iff_mul_le hg).mpr (by rwa [Nat.mul_comm])
  have P : (∑ _i ∈ range R, 1) ≤
      ∑ i ∈ range R, (saved i + lost i + wide i) := by
    exact sum_le_sum (fun i hi => progress i (mem_range.mp hi))
  simp only [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, Nat.cast_id, mul_one] at P
  have bal := balance R le_rfl
  have r : R ≤ 2*B + E/g := by omega
  refine ⟨r, ?_⟩
  have T : m ≤ ∑ i ∈ range R, (H + 1 + lost i) :=
    stop.trans (sum_le_sum (fun i hi => price i (mem_range.mp hi)))
  rw [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, Nat.cast_id] at T
  have mul := Nat.mul_le_mul_right (H+1) r
  nlinarith only [T, mul, marks, Nat.zero_le (dim R), Nat.zero_le B, Nat.zero_le (E/g)]

#print axioms survives_or_costs
#print axioms complete
end PathBudget
