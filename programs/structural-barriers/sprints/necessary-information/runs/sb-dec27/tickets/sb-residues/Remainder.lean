import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Rigidity of the remainder counts, given the group incidence bounds
and the sum over a perfect matching of pair labels. -/
namespace Remainder
open Finset

theorem one_group {L z y n a : ℕ} (hz : 2 ≤ z) (hL : z < L)
    (cover : L * a + 1 ≤ L * y + n) :
    z * a + 1 ≤ z * y + n ∧ (z * a + 1 = z * y + n → n = 1) := by
  rcases lt_trichotomy y a with hy | hy | hy
  · have hh : z * (a - y) < L * (a - y) :=
      Nat.mul_lt_mul_of_pos_right hL (Nat.sub_pos_of_lt hy)
    rw [Nat.mul_sub, Nat.mul_sub] at hh
    have le := Nat.mul_le_mul_left z hy.le
    omega
  · subst y
    omega
  · have hh := Nat.mul_le_mul_left z (show a + 1 ≤ y from hy)
    rw [Nat.mul_add, Nat.mul_one] at hh
    omega

theorem forced {I : Type} [Fintype I] {L z r a c : ℕ}
    (hz : 2 ≤ z) (hL : z < L) (size : Fintype.card I = 2 * z)
    (y n : I → ℕ)
    (groups : ∀ i, L * a + 1 ≤ L * y i + n i)
    (pairs : z * r + ∑ i, n i ≤ z * (c + ∑ i, n i))
    (budget : c + (∑ i, n i) + (∑ i, y i) ≤ r + 2 + Fintype.card I * a) :
    ∀ i, n i = 1 := by
  have upper : (∑ i, (z * y i + n i)) ≤ ∑ _i : I, (z * a + 1) := by
    rw [sum_const, card_univ, Nat.nsmul_eq_mul, sum_add_distrib, ← mul_sum]
    rw [size] at budget ⊢
    nlinarith [Nat.mul_le_mul_left z budget]
  intro i
  by_contra! ne
  have stricter : (∑ _j : I, (z * a + 1)) < ∑ j, (z * y j + n j) := by
    apply sum_lt_sum
    · exact fun j _ => (one_group hz hL (groups j)).1
    · have h := one_group hz hL (groups i)
      exact ⟨i, mem_univ _, lt_of_le_of_ne h.1 (fun e => ne (h.2 e))⟩
  exact not_lt_of_ge upper stricter

#print axioms one_group
#print axioms forced
end Remainder
