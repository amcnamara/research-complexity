import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Sparse outward window probabilities. The polynomial identity is an input. -/
namespace ReturnSupports
open Finset Polynomial

noncomputable def vanish (S : Finset ℕ) : ℝ[X] :=
  (∏ i ∈ S, (X - C (i : ℝ))) ^ 2

theorem price (S : Finset ℕ) : (vanish S).natDegree ≤ 2 * S.card := by
  unfold vanish
  refine natDegree_pow_le.trans (Nat.mul_le_mul_left _ ?_)
  refine (natDegree_prod_le S _).trans ?_
  simp only [natDegree_X_sub_C, sum_const, smul_eq_mul, Nat.cast_id, mul_one, le_refl]

theorem zero_iff (S : Finset ℕ) (i : ℕ) :
    (vanish S).eval (i : ℝ) = 0 ↔ i ∈ S := by
  simp [vanish, eval_prod, Finset.prod_eq_zero_iff, sub_eq_zero]

theorem positive_off (S : Finset ℕ) (i : ℕ) (hi : i ∉ S) :
    0 < (vanish S).eval (i : ℝ) := by
  have h : (vanish S).eval (i : ℝ) ≠ 0 := mt (zero_iff S i).mp hi
  apply lt_of_le_of_ne _ (Ne.symm h)
  rw [vanish, eval_pow]
  exact sq_nonneg _

theorem transport (I S : Finset ℕ) (a b : ℕ → ℝ)
    (outward : ∀ i ∈ I, i ∉ S → a i = 0)
    (returning : ∀ i ∈ I, 0 ≤ b i)
    (agree : ∀ p : ℝ[X], p.natDegree ≤ 2 * S.card →
      ∑ i ∈ I, a i * p.eval (i : ℝ) = ∑ i ∈ I, b i * p.eval (i : ℝ)) :
    ∀ i ∈ I, a i = b i := by
  have h0 := agree (vanish S) (price S)
  have hzero : ∑ i ∈ I, b i * (vanish S).eval (i : ℝ) = 0 := by
    rw [← h0]
    apply sum_eq_zero
    intro i hi
    by_cases hs : i ∈ S
    · exact mul_eq_zero_of_right _ ((zero_iff S i).mpr hs)
    · exact mul_eq_zero_of_left (outward i hi hs) _
  have off : ∀ i ∈ I, i ∉ S → b i = 0 := by
    intro i hi hs
    have hpos := positive_off S i hs
    have hle : b i * (vanish S).eval (i : ℝ) ≤ 0 := by
      rw [← hzero]
      apply single_le_sum _ hi
      intro j hj
      apply mul_nonneg (returning j hj)
      rw [vanish, eval_pow]
      exact sq_nonneg _
    exact le_antisymm (nonpos_of_mul_nonpos_left hle hpos) (returning i hi)
  intro i hi
  by_cases hsi : i ∈ S
  · have ha := agree (vanish (S.erase i)) ((price _).trans
      (Nat.mul_le_mul_left _ (card_le_card (erase_subset _ _))))
    have isolate (f : ℕ → ℝ) (hf : ∀ j ∈ I, j ∉ S → f j = 0) :
        ∑ j ∈ I, f j * (vanish (S.erase i)).eval (j : ℝ) =
          f i * (vanish (S.erase i)).eval (i : ℝ) := by
      apply sum_eq_single_of_mem i hi
      intro j hj ne
      by_cases hj' : j ∈ S
      · exact mul_eq_zero_of_right _ ((zero_iff _ _).mpr (mem_erase.mpr ⟨ne,hj'⟩))
      · exact mul_eq_zero_of_left (hf j hj hj') _
    rw [isolate a outward, isolate b off] at ha
    exact mul_right_cancel₀ (positive_off (S.erase i) i (by simp)).ne' ha
  · rw [outward i hi hsi, off i hi hsi]

-- Conditional on a matching outward window at t and a different return.
-- An abstract cost is zero there and at least one at every other index.
theorem repeat_mass (I : Finset ℕ) (t : ℕ) (ht : t ∈ I) (a b c : ℕ → ℝ)
    (ha : ∀ j ∈ I, 0 ≤ a j) (hb : ∀ j ∈ I, 0 ≤ b j)
    (hit : a t = 1) (miss : b t = 0) (gap : ∀ j ∈ I, j ≠ t → 1 ≤ c j)
    (total : ∑ j ∈ I, a j = ∑ j ∈ I, b j)
    (weighted : ∑ j ∈ I, c j * a j = ∑ j ∈ I, c j * b j) :
    1 ≤ ∑ j ∈ I, c j * a j := by
  calc
    1 = a t := hit.symm
    _ ≤ ∑ j ∈ I, a j := single_le_sum ha ht
    _ = ∑ j ∈ I, b j := total
    _ ≤ ∑ j ∈ I, c j * b j := by
      apply sum_le_sum
      intro j hj
      by_cases eq : j = t
      · simp [eq, miss]
      · exact le_mul_of_one_le_left (hb _ hj) (gap _ hj eq)
    _ = ∑ j ∈ I, c j * a j := weighted.symm

#print axioms repeat_mass
#print axioms price
#print axioms zero_iff
#print axioms positive_off
#print axioms transport

end ReturnSupports
