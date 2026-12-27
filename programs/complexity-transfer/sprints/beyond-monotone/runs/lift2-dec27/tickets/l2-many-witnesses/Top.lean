import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Field

/-! A normalized right inverse after arbitrary restriction of the address rows.
Only unfrozen table cells occur in C. The surviving row characters must be
distinct and different from every lower term. -/
namespace MenuRank
open Finset
variable {C X J : Type} [DecidableEq C]

def sign (b : Bool) : ℚ := if b then -1 else 1

def chi (s : Finset C) (y : C → Bool) : ℚ := ∏ i ∈ s, sign (y i)

def turn (i : C) (y : C → Bool) (j : C) : Bool := if j = i then !(y j) else y j

omit [DecidableEq C] in
theorem same (s : Finset C) (y : C → Bool) : chi s y * chi s y = 1 := by
  unfold chi
  rw [← prod_mul_distrib]
  apply prod_eq_one
  intro i _
  cases h : y i <;> simp [sign]

theorem miss (s : Finset C) (y : C → Bool) (i : C) (hi : i ∉ s) :
    chi s (turn i y) = chi s y := by
  apply prod_congr rfl
  intro j hj
  have h : j ≠ i := fun e => hi (e ▸ hj)
  simp [turn, h]

theorem hit (s : Finset C) (y : C → Bool) (i : C) (hi : i ∈ s) :
    chi s (turn i y) = -chi s y := by
  have a : ∀ z : C → Bool, chi s z = sign (z i) * chi (s.erase i) z :=
    fun z => (mul_prod_erase s (fun j => sign (z j)) hi).symm
  rw [a, a y, miss _ _ i (by simp)]
  cases h : y i <;> simp [turn, sign, h]

variable [Fintype C]

theorem off (s t : Finset C) (i : C) (hs : i ∈ s) (ht : i ∉ t) :
    ∑ y : C → Bool, chi s y * chi t y = 0 := by
  classical
  apply sum_involution (fun y _ => turn i y)
  · intro y _
    rw [hit s y i hs, miss t y i ht]
    ring
  · intro y _ _ he
    have hy := congrFun he i
    cases h : y i <;> simp [turn, h] at hy
  · intro y _
    exact mem_univ _
  · intro y _
    funext j
    by_cases h : j = i <;> simp [turn, h]

theorem orth (s t : Finset C) (h : s ≠ t) :
    ∑ y : C → Bool, chi s y * chi t y = 0 := by
  by_cases hst : s ⊆ t
  · obtain ⟨i, ht, hs⟩ := not_subset.mp (fun hts => h (Subset.antisymm hst hts))
    simp_rw [mul_comm (chi s _) (chi t _)]
    exact off t s i ht hs
  obtain ⟨i, hs, ht⟩ := not_subset.mp hst
  exact off s t i hs ht

variable [Fintype J] [DecidableEq X]

theorem rightInverse (top : X → Finset C) (term : X → J → Finset C)
    (coef : X → J → ℚ) (unique : Function.Injective top)
    (drop : ∀ x j u, term x j ≠ top u) :
    (Matrix.of fun x y => chi (top x) y + ∑ j, coef x j * chi (term x j) y) *
       (Matrix.of fun y u => chi (top u) y / (Fintype.card (C → Bool) : ℚ)) =
       (1 : Matrix X X ℚ) := by
  classical
  have nz : (Fintype.card (C → Bool) : ℚ) ≠ 0 := by
    exact_mod_cast (Fintype.card_ne_zero (α := C → Bool))
  ext x u
  simp only [Matrix.mul_apply, Matrix.of_apply, ← mul_div_assoc, ← Finset.sum_div,
    add_mul, sum_add_distrib, sum_mul]
  have lo : (∑ y : C → Bool, ∑ j, coef x j * chi (term x j) y * chi (top u) y) = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro j _
    simp only [mul_assoc, ← mul_sum, orth _ _ (drop x j u), mul_zero]
  rw [lo, add_zero, Matrix.one_apply]
  by_cases h : x = u
  · subst u
    simp [same, nz]
  · rw [orth _ _ (fun he => h (unique he))]
    simp [h]

#print axioms orth
#print axioms rightInverse
end MenuRank
