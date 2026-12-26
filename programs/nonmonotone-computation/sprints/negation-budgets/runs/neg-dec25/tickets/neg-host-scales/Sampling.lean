import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card

/-! A finite selection lemma for line subgroups. At S, every row of missed
entries is charged to the gain in log-order from adding that row. -/

open Finset

namespace RectangleSampling

variable {X : Type} [Fintype X] [DecidableEq X]

/-- If every set of at most k samples misses more than b entries, the
potential cannot stay below (k+1)b/card X. No division is needed. -/
lemma force_growth (P : Finset X → ℕ) (k b : ℕ)
    (big : ∀ S, #S ≤ k → ∃ x, b + Fintype.card X * P S <
        Fintype.card X * P (insert x S)) :
    ∃ S, #S ≤ k + 1 ∧ (k + 1) * b < Fintype.card X * P S := by
  induction k with
  | zero =>
    obtain ⟨x, hx⟩ := big ∅ (by simp)
    exact ⟨{x}, by simp, by simpa using
      (lt_of_le_of_lt (Nat.le_add_right _ _) hx)⟩
  | succ k ih =>
    obtain ⟨S, hS, h⟩ := ih (fun S hS => big S (by omega))
    obtain ⟨x, hx⟩ := big S hS
    refine ⟨insert x S, (card_insert_le _ _).trans (by omega), ?_⟩
    rw [Nat.succ_mul]
    omega

/-- A deterministic bound for the number of row choices. If the potential
is a sum of integer floor-log-orders over columns then B = L times the
number of columns. The conclusion bounds the average miss fraction by
L/(k+1), independent of the number of rows. -/
theorem sample (P : Finset X → ℕ) (miss : Finset X → X → ℕ)
    (B k : ℕ) (bounded : ∀ S, P S ≤ B)
    (gain : ∀ S x, P S + miss S x ≤ P (insert x S)) :
    ∃ S, #S ≤ k ∧ (k + 1) * (∑ x, miss S x) ≤ Fintype.card X * B := by
  by_contra h
  push Not at h
  let P' (S : Finset X) := (k + 1) * P S
  let b := Fintype.card X * B
  have grow (S : Finset X) (hs : #S ≤ k) :
      ∃ x, b + Fintype.card X * P' S < Fintype.card X * P' (insert x S) := by
    have choose : ∃ x, b < Fintype.card X * ((k + 1) * miss S x) := by
      by_contra hc
      push Not at hc
      have ht := sum_le_sum (s := univ) (fun x _ => hc x)
      rw [← mul_sum, ← mul_sum, sum_const_nat (m := b) (fun _ _ => rfl), card_univ] at ht
      have hpos : 0 < Fintype.card X := by
        by_contra hn
        have eq : (univ : Finset X) = ∅ := card_eq_zero.mp (by rw [card_univ]; omega)
        have := h S hs
        rw [eq, sum_empty, Nat.mul_zero] at this
        omega
      exact (not_lt_of_ge (Nat.le_of_mul_le_mul_left ht hpos)) (h S hs)
    obtain ⟨x, hx⟩ := choose
    have hg := Nat.mul_le_mul_left (Fintype.card X) (Nat.mul_le_mul_left (k + 1) (gain S x))
    rw [Nat.mul_add, Nat.mul_add] at hg
    exact ⟨x, lt_of_lt_of_le (by unfold P'; omega) hg⟩
  obtain ⟨S, _, hS⟩ := force_growth P' k b grow
  have upper := Nat.mul_le_mul_left (Fintype.card X) (Nat.mul_le_mul_left (k+1) (bounded S))
  unfold P' b at hS
  rw [Nat.mul_left_comm] at hS
  exact (not_lt_of_ge upper) hS

#print axioms sample

end RectangleSampling
