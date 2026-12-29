import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

namespace Weighted
open Finset

variable {n p s : ℕ}

theorem weighted (F : Finset (Finset (Fin n))) :
    F.card * 4^n ≤ 4^F.vcDim * 5^n := by
  have step (w : Finset (Fin n)) (hw : w ∈ F.shatterer) :
      4^n ≤ 4^F.vcDim * (1^w.card * 4^(n-w.card)) := by
    have a := (mem_shatterer.mp hw).card_le_vcDim
    have b : w.card ≤ n := by simpa using card_le_univ w
    rw [one_pow, one_mul, ← pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  calc
    _ ≤ F.shatterer.card * 4^n := Nat.mul_le_mul_right _ (card_le_card_shatterer _)
    _ = ∑ _w ∈ F.shatterer, 4^n := by simp
    _ ≤ ∑ w ∈ F.shatterer, 4^F.vcDim * (1^w.card * 4^(n-w.card)) :=
      sum_le_sum step
    _ ≤ ∑ w : Finset (Fin n), 4^F.vcDim * (1^w.card * 4^(n-w.card)) :=
      sum_le_sum_of_subset (subset_univ _)
    _ = _ := by
      rw [← mul_sum]
      simpa using congrArg (fun j : ℕ => 4^F.vcDim * j)
        (Fintype.sum_pow_mul_eq_add_pow (Fin n) (1:ℕ) 4)

theorem budget (small : 3*s ≤ n) : 4^s * 5^n ≤ 8^n := by
  obtain ⟨j,h⟩ := Nat.exists_eq_add_of_le small
  rw [h, pow_add, pow_add, pow_mul, pow_mul, ← Nat.mul_assoc, ← mul_pow]
  exact Nat.mul_le_mul (Nat.pow_le_pow_left (by decide) _)
    (Nat.pow_le_pow_left (by decide) _)

theorem volume (F : Finset (Finset (Fin n))) (small : 3*s ≤ n) :
    F.card * 4^s ≤ 2^n * 4^F.vcDim := by
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 4^n from Nat.pow_pos (by decide))
  calc
    _ = (F.card * 4^n) * 4^s := by ac_rfl
    _ ≤ (4^F.vcDim * 5^n) * 4^s := Nat.mul_le_mul_right _ (weighted F)
    _ = 4^F.vcDim * (4^s * 5^n) := by ac_rfl
    _ ≤ 4^F.vcDim * 8^n := Nat.mul_le_mul_left _ (budget small)
    _ = _ := by rw [show (8:ℕ) = 2*4 by decide, mul_pow]; ring

/-- A first class of size c has a conditional next-letter set F with
    c ≤ |F|^p. The reply can encode B labels. The hypothesis "tests"
    is the price of the distinguishable lists from Tests.lean. -/
theorem first_class (F : Finset (Finset (Fin n))) (small : 3*s ≤ n)
    (c B G : ℕ) (tree : c ≤ F.card^p) (full : c ≤ (2^n)^p)
    (tests : (4^p)^(min s F.vcDim - G) ≤ B) :
    c * (4^p)^s ≤ (2^n)^p * (B * (4^p)^G) := by
  have room : (4^p)^(min s F.vcDim) ≤ B * (4^p)^G := by
    calc
      _ ≤ (4^p)^(min s F.vcDim - G + G) :=
        Nat.pow_le_pow_right (Nat.pow_pos (by decide)) (by omega)
      _ ≤ _ := by rw [pow_add]; exact Nat.mul_le_mul_right _ tests
  by_cases e : s ≤ F.vcDim
  · rw [min_eq_left e] at room
    exact Nat.mul_le_mul full room
  rw [min_eq_right (by omega : F.vcDim ≤ s)] at room
  calc
    _ ≤ F.card^p * (4^p)^s := Nat.mul_le_mul_right _ tree
    _ = (F.card * 4^s)^p := by rw [mul_pow, ← pow_mul, ← pow_mul, Nat.mul_comm p s]
    _ ≤ (2^n * 4^F.vcDim)^p := Nat.pow_le_pow_left (volume F small) _
    _ = (2^n)^p * (4^p)^F.vcDim := by
      rw [mul_pow, ← pow_mul 4, ← pow_mul 4, Nat.mul_comm F.vcDim p]
    _ ≤ _ := Nat.mul_le_mul_left _ room

#print axioms weighted
#print axioms budget
#print axioms volume
#print axioms first_class
end Weighted
