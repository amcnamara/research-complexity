import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SignedSupport
open Finset

/-- Two strictly positive weights on the same mask support give
    simultaneous vanishing of each nonnegative averaged coefficient. -/
theorem same_zero {ι : Type*} [Fintype ι] (c u v : ι → ℝ)
    (hc : ∀ i, 0 ≤ c i) (hu : ∀ i, 0 < u i) (hv : ∀ i, 0 < v i) :
    (∑ i, u i * c i) = 0 ↔ (∑ i, v i * c i) = 0 := by
  have reduce (w : ι → ℝ) (hw : ∀ i, 0 < w i) :
      (∑ i, w i * c i) = 0 ↔ ∀ i, c i = 0 := by
    constructor
    · intro h i
      have hi := (sum_eq_zero_iff_of_nonneg
        (s := univ) (fun j _ => mul_nonneg (hw j).le (hc j))).mp h i (mem_univ i)
      exact (mul_eq_zero.mp hi).resolve_left (hw i).ne'
    · intro h
      simp [h]
  rw [reduce u hu, reduce v hv]

/-- A strict payment at the loser and zero at the winner require a
    strict correction at one of them, with known sign. -/
theorem orient (p q x y a b : ℝ) (hq : 0 ≤ q)
    (same : p = 0 ↔ q = 0) (ha : 0 < a) (hb : 0 < b)
    (lose : 0 < p - a*x) (win : q - b*y = 0) :
    (p = 0 ∧ x < 0) ∨ (0 < q ∧ 0 < y) := by
  by_cases h : p = 0
  · left
    refine ⟨h, ?_⟩
    by_contra! h'
    linarith [mul_nonneg ha.le h']
  · right
    have pos := lt_of_le_of_ne hq (Ne.symm (mt same.mpr h))
    refine ⟨pos, ?_⟩
    by_contra! h'
    linarith [mul_nonpos_of_nonneg_of_nonpos hb.le h']

/-- The two disjoint crossed sets have been split by orientation.
    Some row gets at least s indices and one sign gets at least half. -/
theorem two_charges (s a b c d : ℕ) (ab : s ≤ a+b) (cd : s ≤ c+d) :
    (s ≤ a+d ∧ (s ≤ 2*a ∨ s ≤ 2*d)) ∨
    (s ≤ c+b ∧ (s ≤ 2*c ∨ s ≤ 2*b)) := by omega

#print axioms same_zero
#print axioms orient
#print axioms two_charges
end SignedSupport
