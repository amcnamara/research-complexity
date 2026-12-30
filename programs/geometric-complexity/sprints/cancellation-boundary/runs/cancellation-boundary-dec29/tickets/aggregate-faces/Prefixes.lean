import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AggregateFaces

open Finset

/-- One dyadic merge. Local indices on the right acquire the left length. -/
theorem shift {ι : Type} (s : Finset ι) (a x : ι → ℤ) (d : ℤ) :
    (∑ i ∈ s, (d+a i)*x i) = (∑ i ∈ s, a i*x i) + d*(∑ i ∈ s, x i) := by
  simp only [add_mul, sum_add_distrib, mul_sum, add_comm]

theorem variance {ι : Type} (s : Finset ι) (a : ι → ℤ) (c : ℤ) :
    (∑ i ∈ s, (a i-c)^2) =
      (∑ i ∈ s, a i^2) - 2*c*(∑ i ∈ s, a i) + (s.card : ℤ)*c^2 := by
  have per : ∀ i, (a i-c)^2 = a i^2 - 2*c*a i + c^2 := by intro i; ring
  simp only [per, sum_add_distrib, sum_sub_distrib, sum_const, nsmul_eq_mul, mul_sum]

theorem onDiagonal {ι : Type} (s : Finset ι) (a : ι → ℤ) (c : ℤ) :
    (∑ i ∈ s, (a i-c)^2) = 0 ↔ ∀ i ∈ s, a i = c := by
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg (a i-c))]
  simp [sq_eq_zero_iff, sub_eq_zero]

/-- The prefix beats any other selection of the same cardinality.
    The cardinality is supplied as t and the competing set as 0-1 entries. -/
theorem minimumPrefix {ι : Type} [Fintype ι] (r x : ι → ℤ) (t : ℤ)
    (binary : ∀ i, x i = 0 ∨ x i = 1)
    (same : (∑ i, x i) = ∑ i, if r i ≤ t then (1:ℤ) else 0) :
    let y := fun i => if r i ≤ t then (1:ℤ) else 0
    (∑ i, r i*y i) ≤ (∑ i, r i*x i) ∧
    ((∑ i, r i*y i) = (∑ i, r i*x i) ↔ ∀ i, x i = y i) := by
  let y := fun i => if r i ≤ t then (1:ℤ) else 0
  let g := fun i => (2*r i-2*t-1)*(x i-y i)
  have pos (i : ι) : 0 ≤ g i ∧ (g i = 0 ↔ x i = y i) := by
    rcases binary i with h | h <;> by_cases k : r i ≤ t <;>
      simp [g, y, h, k] <;> omega
  have formula : (∑ i, g i) = 2*((∑ i, r i*x i) - (∑ i, r i*y i)) := by
    have localId (i : ι) : g i =
        2*(r i*x i - r i*y i) - (2*t+1)*(x i-y i) := by unfold g; ring
    change (∑ i, x i) = ∑ i, y i at same
    simp only [localId, sum_sub_distrib, ← mul_sum, same, sub_self, mul_zero, sub_zero]
  have ge : 0 ≤ ∑ i, g i := sum_nonneg fun i _ => (pos i).1
  constructor
  · change (∑ i, r i*y i) ≤ _
    linarith
  constructor
  · intro heq
    change (∑ i, r i*y i) = _ at heq
    have hz : (∑ i, g i) = 0 := by linarith
    have h := (sum_eq_zero_iff_of_nonneg (fun i _ => (pos i).1)).mp hz
    exact fun i => (pos i).2.mp (h i (mem_univ _))
  · intro hall
    have e : x = y := funext hall
    rw [e]

#print axioms shift
#print axioms variance
#print axioms onDiagonal
#print axioms minimumPrefix

end AggregateFaces
