import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Three successive row-column pairings bound the diagonal mass of
   one nonnegative product, even when reverse cells are very large. -/
namespace PriceCycle
open Finset

variable {I : Type*} [LinearOrder I] {r : ℝ} {a b : I → ℝ}

theorem triple (hr : 0 < r) (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (up : ∀ i j, i < j → a i * b j ≤ r^3)
    (back : ∀ i j, r^3 * (a i * b j) ≤ 1)
    {i j k : I} (ij : i < j) (jk : j < k)
    (hi : r < a i*b i) (hj : r < a j*b j) (hk : r < a k*b k) : False := by
  have lower : r^3 < a i*b i*(a j*b j)*(a k*b k) := by
    rw [pow_succ, sq]
    exact mul_lt_mul_of_pos (mul_lt_mul_of_pos hi hj hr (hr.trans hj)) hk
      (mul_pos hr hr) (hr.trans hk)
  have r3 : 0 ≤ r^3 := pow_nonneg hr.le _
  have upper : a i*b i*(a j*b j)*(a k*b k) ≤ r^3 := calc
    _ = (a i*b j)*((a j*b k)*(a k*b i)) := by ring
    _ ≤ r^3*(r^3*(a k*b i)) := by
      apply mul_le_mul (up i j ij)
      · exact mul_le_mul_of_nonneg_right (up j k jk) (mul_nonneg (ha _) (hb _))
      · exact mul_nonneg (mul_nonneg (ha _) (hb _)) (mul_nonneg (ha _) (hb _))
      · exact r3
    _ ≤ r^3*1 := mul_le_mul_of_nonneg_left (back k i) r3
    _ = r^3 := mul_one _
  exact not_lt_of_ge upper lower

theorem diagonal [Fintype I] (hr : 0 < r) (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (up : ∀ i j, i < j → a i * b j ≤ r^3)
    (back : ∀ i j, r^3 * (a i * b j) ≤ 1)
    (diag : ∀ i, a i * b i ≤ 1) :
    ∑ i, a i*b i ≤ 2 + (Fintype.card I : ℝ)*r := by
  classical
  let s := univ.filter (fun i => r < a i*b i)
  have card : s.card ≤ 2 := by
    by_cases ne : s.Nonempty
    · let i := s.min' ne
      let k := s.max' ne
      have sub : s ⊆ {i, k} := by
        intro j hj
        rw [mem_insert, mem_singleton]
        by_contra! h
        have ij := lt_of_le_of_ne (min'_le s j hj) h.1.symm
        have jk := lt_of_le_of_ne (le_max' s j hj) h.2
        exact triple hr ha hb up back ij jk
          (mem_filter.mp (min'_mem s ne)).2 (mem_filter.mp hj).2 (mem_filter.mp (max'_mem s ne)).2
      exact (card_le_card sub).trans card_le_two
    · simp [not_nonempty_iff_eq_empty.mp ne]
  have cnt : (s.card : ℝ) ≤ 2 := by exact_mod_cast card
  calc
    _ ≤ ∑ i : I, ((if r < a i*b i then (1 : ℝ) else 0) + r) := by
      refine sum_le_sum ?_
      intro i _
      split <;> linarith [diag i]
    _ = (s.card : ℝ) + (Fintype.card I : ℝ)*r := by
      rw [sum_add_distrib, ← sum_filter]
      simp [s]
    _ ≤ _ := add_le_add_right cnt _

#print axioms triple
#print axioms diagonal
end PriceCycle
