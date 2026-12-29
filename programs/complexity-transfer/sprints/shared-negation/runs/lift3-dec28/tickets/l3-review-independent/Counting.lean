import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod

/-! Finite counting for one mask. Translations between output fibres allow
a direct bound without assuming independence across different witnesses. -/
namespace IndependentReview
open Finset

variable {A I Y : Type*} [Fintype A] [Fintype Y]

theorem fibreBound (bad : Finset A) (test : A → Y)
    (move : Y → A → A) (inj : ∀ y, Function.Injective (move y))
    (reads : ∀ y, ∀ a ∈ bad, test (move y a) = y) :
    bad.card * Fintype.card Y ≤ Fintype.card A := by
  let enc : ↥bad × Y → A := fun p => move p.2 p.1.val
  have one : Function.Injective enc := by
    rintro ⟨x, y⟩ ⟨x', y'⟩ eq
    change move y x.val = move y' x'.val at eq
    have h : y = y' := by rw [← reads y x.val x.property, eq, reads y' _ x'.property]
    subst y'
    have u : x = x' := Subtype.ext (inj y eq)
    rw [u]
  simpa using Fintype.card_le_of_injective enc one

theorem onePrefix (witness : Finset I) (events : I → Finset A) (bad : Finset A)
    (a k gap : ℕ) (slack : a + gap ≤ k)
    (count : witness.card ≤ 2^a)
    (cover : ∀ x ∈ bad, ∃ i ∈ witness, x ∈ events i)
    (hit : ∀ i ∈ witness, (events i).card * 2^k ≤ Fintype.card A) :
    bad.card * 2^gap ≤ Fintype.card A := by
  classical
  have sub : bad ⊆ witness.biUnion events := fun x hx => mem_biUnion.mpr (cover x hx)
  have first : bad.card ≤ ∑ i ∈ witness, (events i).card :=
    (card_le_card sub).trans card_biUnion_le
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^a by exact Nat.pow_pos (by decide))
  calc
    _ = bad.card * 2^(a+gap) := by rw [pow_add]; ac_rfl
    _ ≤ (∑ i ∈ witness, (events i).card) * 2^k :=
      Nat.mul_le_mul first (Nat.pow_le_pow_right (by decide) slack)
    _ ≤ ∑ _i ∈ witness, Fintype.card A := by
      rw [sum_mul]
      exact sum_le_sum hit
    _ ≤ _ := by
      rw [sum_const, nsmul_eq_mul, Nat.mul_comm (Fintype.card A)]
      exact Nat.mul_le_mul_right _ count

theorem threePrefixes (g : ℕ) (enough : 2 ≤ g) (p u q bad : Finset A)
    (cover : ∀ a ∈ bad, a ∈ p ∨ a ∈ u ∨ a ∈ q)
    (full : p.card * 2^g ≤ Fintype.card A)
    (short : u.card * 2^g ≤ Fintype.card A)
    (dual : q.card * 2^(g-1) ≤ Fintype.card A) :
    bad.card * 2^(g-2) ≤ Fintype.card A := by
  classical
  have sub : bad ⊆ p ∪ (u ∪ q) := by
    intro a ha
    simpa only [mem_union] using cover a ha
  have bound : bad.card ≤ p.card + (u.card + q.card) :=
    (card_le_card sub).trans ((card_union_le _ _).trans
      (Nat.add_le_add_left (card_union_le _ _) _))
  have scaled := Nat.mul_le_mul_right (2^(g-2)) bound
  rw [Nat.add_mul, Nat.add_mul] at scaled
  have eq : 2^g = (2:ℕ)^(g-2)*4 := by
    calc
      _ = (2:ℕ)^(g-2+2) := by rw [Nat.sub_add_cancel enough]
      _ = _ := by rw [pow_add, show (2:ℕ)^2 = 4 by decide]
  have prev : 2^(g-1) = (2:ℕ)^(g-2)*2 := by rw [← pow_succ, show g-2+1=g-1 by omega]
  rw [eq, ← mul_assoc] at full short
  rw [prev, ← mul_assoc] at dual
  omega

#print axioms fibreBound
#print axioms onePrefix
#print axioms threePrefixes
end IndependentReview
