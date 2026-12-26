import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Sparse
open Finset

/-- The same active-slot addresses index all the statistics.
    A nonconstant local feature accepts at most r of the cyclic yes choices
    and rejects at most r of the row-deleted no choices. -/
theorem average {I Z : Type} [Fintype I] [Fintype Z]
    (r : ℝ) (w : I → ℝ) (a b : I → Z → ℝ)
    (pos : ∀ i, 0 ≤ w i) (unit : ∑ i, w i = 1)
    (few : ∀ i, (∑ z, a i z) ≤ r)
    (many : ∀ i, (∑ z, (1 - b i z)) ≤ r) :
    ∑ z, (∑ i, w i * (a i z + (1 - b i z))) ≤ 2*r := by
  rw [sum_comm]
  calc
    _ ≤ ∑ i, w i * (2*r) := by
      apply sum_le_sum
      intro i _
      rw [← mul_sum, sum_add_distrib]
      exact mul_le_mul_of_nonneg_left (by linarith [few i, many i]) (pos i)
    _ = 2*r := by rw [← sum_mul, unit, one_mul]

/-- No statistic drops at the chosen common column. Statistics constant
    on the slot have zero cost and need no normalization. -/
theorem column {I Z : Type} [Fintype I] [Fintype Z] [Nonempty Z]
    (R : ℝ) (cost : I → Z → ℝ) (a b : I → Z → ℝ)
    (pos : ∀ i z, 0 ≤ cost i z)
    (drop : ∀ i z, b i z < a i z → 1 < cost i z)
    (bound : ∀ i, ∑ z, cost i z ≤ R)
    (room : (Fintype.card I : ℝ) * R ≤ Fintype.card Z) :
    ∃ z, ∀ i, a i z ≤ b i z := by
  have total : (∑ z, ∑ i, cost i z) ≤ (Fintype.card Z : ℝ) := by
    rw [sum_comm]
    calc
      _ ≤ ∑ _i : I, R := sum_le_sum (fun i _ => bound i)
      _ ≤ (Fintype.card Z : ℝ) := by simpa using room
  by_contra! bad
  have too : (∑ _z : Z, (1:ℝ)) < ∑ z, ∑ i, cost i z := by
    apply sum_lt_sum_of_nonempty univ_nonempty
    intro z _
    obtain ⟨i,hi⟩ := bad z
    exact lt_of_lt_of_le (drop i z hi)
      (single_le_sum (f := fun j => cost j z) (fun j _ => pos j z) (mem_univ i))
  exact (not_lt_of_ge total) (by simpa using too)

/-- A fixed guard address at a yes word and a later no word. -/
theorem band (w u D a : Nat) (gap : w+D ≤ u) :
    a ≤ w → a+D ≤ u := by omega

theorem change (i j : Nat) (a b : Bool) (before : i ≤ j)
    (same : i = j → a = true → b = true) :
    2*i+a.toNat ≤ 2*j+b.toNat := by
  cases a <;> cases b <;> simp at * <;> omega

#print axioms average
#print axioms column
#print axioms band
#print axioms change
end Sparse
