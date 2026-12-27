import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Ring

/- Monomial form of the excess correction. The x values can themselves be
indeterminates in a commutative polynomial ring. -/
namespace ExcessCorrection
open Finset
variable {R I : Type} [CommRing R] [Fintype I] [DecidableEq I]

def weight (x : R) (j : ℕ) : R := x * (1 - x)^j + (1 - x) * (-x)^j

def term (x : R) (m j : ℕ) : R := weight x j * x^(m-j) * m.choose j

theorem single (x : R) (m : ℕ) :
    (∑ j ∈ range (m+1), term x m j) = if m = 0 then 1 else x := by
  calc
    _ = x * ((1 - x) + x)^m + (1 - x) * ((-x) + x)^m := by
      rw [add_pow (1 - x) x, add_pow (-x) x, mul_sum, mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro j _
      unfold term weight
      ring
    _ = _ := by
      by_cases h : m = 0
      · simp [h]
      · simp [h, zero_pow h]

def supportSize (m : I → ℕ) : ℕ := ∑ i, if m i = 0 then 0 else 1

omit [DecidableEq I] in
theorem budget (m a : I → ℕ) (h : ℕ)
    (hm : ∑ i, m i ≤ supportSize m + h)
    (ha : ∀ i, a i ≤ m i) (hs : ∀ i, a i ≠ 1) :
    ∑ i, a i ≤ 2*h := by
  have hcost : (∑ i, a i) + 2 * supportSize m ≤ 2 * ∑ i, m i := by
    unfold supportSize
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    have := ha i
    have := hs i
    split <;> omega
  omega

theorem truncated (x : I → R) (m : I → ℕ) (h : ℕ)
    (hm : ∑ i, m i ≤ supportSize m + h) :
    (∑ a ∈ (Fintype.piFinset (fun i => range (m i+1))).filter
        (fun a => (∑ i, a i) ≤ 2*h), ∏ i, term (x i) (m i) (a i)) =
    ∏ i, if m i = 0 then 1 else x i := by
  simp_rw [← single]
  rw [prod_univ_sum]
  apply sum_subset (filter_subset _ _)
  intro a ha hskip
  have bound : ∀ i, a i ≤ m i := fun i =>
    Nat.le_of_lt_succ (mem_range.mp (Fintype.mem_piFinset.mp ha i))
  by_cases h1 : ∃ i, a i = 1
  · obtain ⟨i, hi⟩ := h1
    apply prod_eq_zero (mem_univ i)
    rw [hi]
    have hz : weight (x i) 1 = 0 := by unfold weight; ring
    simp [term, hz]
  · exact False.elim (hskip (mem_filter.mpr ⟨ha, budget m a h hm bound (not_exists.mp h1)⟩))

#print axioms ExcessCorrection.truncated
end ExcessCorrection
