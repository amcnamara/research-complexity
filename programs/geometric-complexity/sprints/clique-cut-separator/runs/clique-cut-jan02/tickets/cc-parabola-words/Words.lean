import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleWords
open Finset

variable {ι : Type*}

/-- Clipping each term separately retains unit coverage. -/
theorem clip (I : Finset ι) (p : ι → ℝ) (hp : ∀ i ∈ I, 0 ≤ p i)
    (h : 1 ≤ ∑ i ∈ I, p i) : 1 ≤ ∑ i ∈ I, min 1 (p i) := by
  by_cases ht : ∃ j ∈ I, 1 ≤ p j
  · obtain ⟨j, hj, ht⟩ := ht
    have he := single_le_sum (f := fun i => min 1 (p i))
      (fun i hi => le_min zero_le_one (hp i hi)) hj
    simpa [min_eq_left ht] using he
  · push_neg at ht
    exact h.trans (sum_le_sum fun i hi => le_min (ht i hi).le le_rfl)

/-- Prefix coefficients need not be picked before seeing the coloring.
Their sum is the largest clipped row weight. -/
theorem prefixBound (I : Finset ι) (p a : ι → ℝ) (B : ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (ht : ∑ i ∈ I, p i ≤ 1)
    (ha : ∀ i ∈ I, a i ≤ B) (hb : 0 ≤ B) :
    ∑ i ∈ I, p i * a i ≤ B := by
  calc
    _ ≤ ∑ i ∈ I, p i * B :=
      sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (ha i hi) (hp i hi)
    _ ≤ B := by rw [← sum_mul]; simpa using mul_le_mul_of_nonneg_right ht hb

/-- At a tight word, removing all word-constant terms leaves equal
positive and negative payments, without a bound on either one. -/
theorem balance (I : Finset ι) (c g : ι → ℝ)
    (h : ∑ i ∈ I, c i * g i = 0) :
    ∑ i ∈ I, c i * max (g i) 0 = ∑ i ∈ I, c i * max (-g i) 0 := by
  apply sub_eq_zero.mp
  rw [← sum_sub_distrib]
  refine Eq.trans ?_ h
  refine sum_congr rfl fun i _ => ?_
  rcases le_total (g i) 0 with h' | h'
  · rw [max_eq_right h', max_eq_left (neg_nonneg.mpr h')]
    ring
  · rw [max_eq_left h', max_eq_right (neg_nonpos.mpr h')]
    ring

/-- The signed pair representation at a nonmonochromatic triple has
one equal pair and two unequal pairs. -/
theorem sharp :
    (1/2 - 1/6 : ℝ) - 2*(1/6) = 0 ∧
    3*(1/2 - 1/6 : ℝ) = 1 ∧ (3/4 : ℝ)*(2/6) = 1/4 := by
  constructor
  · ring
  · constructor <;> ring

#print axioms clip
#print axioms prefixBound
#print axioms balance
#print axioms sharp
end TripleWords
