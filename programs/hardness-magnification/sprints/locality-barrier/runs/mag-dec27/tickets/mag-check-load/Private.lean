import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Positivity

/-! Finite steps for concentration with shared inputs. -/

namespace PrivateCheck
open Finset

/-- At each external fixing, terms other than the singleton are independent
of its private assignment. This is a sum over *fair private words*, with
no conditional claim about the law on low-cost tables. -/
theorem private_cancel {I P : Type*} [Fintype I] [DecidableEq I] [Fintype P]
    (f : I → P → ℝ) (i : I) (fixed : I → ℝ)
    (outside : ∀ j, j ≠ i → ∀ x, f j x = fixed j)
    (centered : ∑ x, f i x = 0) :
    ∑ x, ∏ j, f j x = 0 := by
  calc
    _ = ∑ x, f i x * ∏ j ∈ univ.erase i, fixed j := by
      refine sum_congr rfl fun x _ => ?_
      rw [← mul_prod_erase univ (fun j => f j x) (mem_univ i)]
      congr 1
      exact prod_congr rfl fun j hj => outside j (mem_erase.mp hj).1 x
    _ = 0 := by rw [← sum_mul, centered, zero_mul]

/-- One character coordinate from each singleton occurrence survives.
The private witness may depend on the character chosen in that term. -/
theorem survive {I A : Type*} [Fintype I] [DecidableEq A]
    (marks : Finset I) (support : I → Finset A) (w : I → A)
    (inside : ∀ i ∈ marks, w i ∈ support i)
    (alone : ∀ i ∈ marks, ∀ j, j ≠ i → w i ∉ support j)
    (result : Finset A)
    (odd : ∀ a, Odd ((univ.filter fun i => a ∈ support i).card) → a ∈ result) :
    marks.card ≤ result.card := by
  classical
  apply card_le_card_of_injOn w
  · intro i hi
    apply odd
    have h : (univ.filter fun j => w i ∈ support j) = {i} := by
      ext j
      simp only [mem_filter, mem_univ, true_and, mem_singleton]
      exact ⟨fun hj => by_contra fun ne => alone i hi j ne hj,
        fun e => e.symm ▸ inside i hi⟩
    rw [h, card_singleton]
    exact odd_one
  · intro i hi j hj he
    by_contra ne
    exact alone i hi j (Ne.symm ne) (he.symm ▸ inside j hj)

/-- A moment transfer with an arbitrary upper estimate per tuple. In
particular the estimate can charge rare exceptional tuples at full cost. -/
theorem transfer {Ω J : Type*} [Fintype Ω] [Fintype J]
    (p : Ω → ℝ) (hp : ∀ x, 0 ≤ p x) (F : Ω → J → ℝ)
    (m : ℕ) (a : ℝ) (ha : 0 ≤ a)
    (bound : (Fin (2*m) → J) → ℝ)
    (mom : ∀ w : Fin (2*m) → J,
      (∑ x, p x * ∏ i, F x (w i)) ≤ bound w) :
    a ^ (2*m) * (∑ x, if a < |∑ j, F x j| then p x else 0) ≤ ∑ w, bound w := by
  classical
  calc
    _ ≤ ∑ x, p x * (∑ j, F x j) ^ (2*m) := by
      rw [mul_sum]
      apply sum_le_sum
      intro x _
      conv_rhs => rw [← Even.pow_abs (even_two_mul m)]
      split
      · rename_i h
        rw [mul_comm]
        exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ha h.le _) (hp x)
      · rw [mul_zero]
        exact mul_nonneg (hp x) (by positivity)
    _ = ∑ w : Fin (2*m) → J, ∑ x, p x * ∏ i, F x (w i) := by
      simp only [Fintype.sum_pow, mul_sum]
      rw [sum_comm]
    _ ≤ _ := sum_le_sum fun w _ => mom w

#print axioms private_cancel
#print axioms survive
#print axioms transfer

end PrivateCheck
