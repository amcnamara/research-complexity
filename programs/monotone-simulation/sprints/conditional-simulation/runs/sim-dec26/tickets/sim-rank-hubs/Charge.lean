import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Deterministic accounting in the packing tree. All weights are real. -/
namespace HubCharge
open Finset

/-- A positive remainder at the end would require a strictly decreasing
outside endpoint count at every previous level and one endpoint left. -/
theorem exhaust (d : ℕ) (count : ℕ → ℕ) (rem : ℕ → ℝ) (arity : count 0 ≤ d)
    (step : ∀ i < d, 0 < rem (i+1) → 0 < rem i ∧ count (i+1) < count i)
    (live : 0 < rem d → 0 < count d) : rem d ≤ 0 := by
  have aux : ∀ i ≤ d, 0 < rem i → count i + i ≤ d := by
    intro i
    induction i with
    | zero => exact fun _ _ => arity
    | succ i ih =>
      intro h hp
      obtain ⟨prev, dec⟩ := step i h hp
      have := ih (by omega) prev
      omega
  by_contra! h
  have := aux d (le_refl d) h
  have := live h
  omega

variable {I E : Type}

/-- For a high-loss pivot avoiding all anchors, normalize the weights by
the loss scale. Either its unit cap fills once, or each contributing pair
has its remainder charged to allocations until exhaustion. -/
theorem heavy (d : ℕ) (hd : 0 < d) (lost : Finset I)
    (count : I → ℕ → ℕ) (rem : I → ℕ → ℝ) (z : ℕ → I → ℝ) (load : ℕ → ℝ)
    (high : 1 ≤ ∑ j ∈ lost, rem j 0)
    (budget : ∀ i < d, (∑ j ∈ lost, z i j) ≤ load i)
    (arity : ∀ j ∈ lost, count j 0 ≤ d)
    (persist : ∀ j ∈ lost, ∀ i < d, load i < 1 →
      rem j i - rem j (i+1) ≤ z i j ∧
      (0 < rem j (i+1) → 0 < rem j i ∧ count j (i+1) < count j i))
    (live : ∀ j ∈ lost, 0 < rem j d → 0 < count j d) :
    ∃ i < d, 1 / (d : ℝ) ≤ load i := by
  have hd' : (1 : ℝ) ≤ d := by exact_mod_cast hd
  by_contra! low
  have small (i : ℕ) (hi : i < d) : load i < 1 :=
    lt_of_lt_of_le (low i hi) (div_le_self (by norm_num) hd')
  have charge (j : I) (hj : j ∈ lost) : rem j 0 ≤ ∑ i ∈ range d, z i j := by
    have zero := exhaust d (count j) (rem j) (arity j hj)
      (fun i hi => (persist j hj i hi (small i hi)).2) (live j hj)
    have le : ∑ i ∈ range d, (rem j i - rem j (i+1)) ≤ ∑ i ∈ range d, z i j :=
      sum_le_sum fun i hi => (persist j hj i (mem_range.mp hi) (small i (mem_range.mp hi))).1
    rw [sum_range_sub'] at le
    linarith
  have bound : 1 ≤ ∑ i ∈ range d, load i := by
    apply high.trans
    apply (sum_le_sum charge).trans
    rw [sum_comm]
    exact sum_le_sum fun i hi => budget i (mem_range.mp hi)
  have strict : (∑ i ∈ range d, load i) < ∑ _i ∈ range d, (1 : ℝ) / d :=
    sum_lt_sum_of_nonempty ⟨0, mem_range.mpr hd⟩ fun i hi => low i (mem_range.mp hi)
  rw [sum_const, card_range, nsmul_eq_mul, mul_one_div, div_self (by linarith : (d : ℝ) ≠ 0)] at strict
  exact (not_lt.mpr bound) strict

/-- Successful portions of the same occurrence can be assigned to at most
one inserted pivot. Summing the charged increases is then sound. -/
theorem pay (pivots : Finset E) (features : Finset I) (z : E → I → ℝ)
    (gain : I → ℝ) (amount : ℝ)
    (nonneg : ∀ j ∈ features, 0 ≤ gain j)
    (le : ∀ f ∈ pivots, ∀ j ∈ features, z f j ≤ gain j)
    (exclusive : ∀ j ∈ features, ∀ f ∈ pivots, ∀ g ∈ pivots,
      z f j ≠ 0 → z g j ≠ 0 → f = g)
    (enough : ∀ f ∈ pivots, amount ≤ ∑ j ∈ features, z f j) :
    (pivots.card : ℝ) * amount ≤ ∑ j ∈ features, gain j := by
  rw [← nsmul_eq_mul, ← sum_const]
  apply (sum_le_sum enough).trans
  rw [sum_comm]
  refine sum_le_sum fun j hj => ?_
  by_cases has : ∃ f ∈ pivots, z f j ≠ 0
  · obtain ⟨f, hf, nz⟩ := has
    rw [sum_eq_single f (fun g hg ne => by
      by_contra gn
      exact ne (exclusive j hj g hg f hf gn nz)) (fun miss => (miss hf).elim)]
    exact le f hf j hj
  · have zero : ∀ f ∈ pivots, z f j = 0 := by simpa using has
    rw [sum_eq_zero zero]
    exact nonneg j hj

#print axioms exhaust
#print axioms heavy
#print axioms pay
end HubCharge
