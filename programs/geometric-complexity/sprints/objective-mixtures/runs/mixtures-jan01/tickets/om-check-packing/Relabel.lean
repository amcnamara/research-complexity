import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! For a pair of distinct triangles, leave a whole bank where they differ
until last. Then count deletions over the finite set of all placements. -/
namespace PackingReview
open Finset

/-- A pair of images without replacement. A and B are the possible
completions of the two triangles once the other two banks are fixed. -/
theorem last_bank {I : Type*} [DecidableEq I] (s A B : Finset I) (k : ℕ)
    (size : 2 ≤ s.card) (ha : A.card ≤ k) (hb : B.card ≤ k) :
    (s.offDiag ∩ (A ×ˢ B)).card * s.card^2 ≤ s.offDiag.card * (2*k^2) := by
  have small : (s.offDiag ∩ (A ×ˢ B)).card ≤ k^2 := by
    refine (card_le_card inter_subset_right).trans ?_
    rw [card_product,pow_two]
    exact Nat.mul_le_mul ha hb
  have den : s.card^2 ≤ 2*s.offDiag.card := by
    have h := Nat.mul_le_mul_left s.card size
    rw [offDiag_card,pow_two]
    omega
  exact (Nat.mul_le_mul small den).trans (by apply le_of_eq; ring)

/-- Indicators are summed in both orders. No independence between the
survival events for different marks is required. -/
theorem incidence {P A : Type*} [DecidableEq A]
    (pool : Finset P) (marks : Finset A) (hits : P → Finset A)
    (within : ∀ p ∈ pool, hits p ⊆ marks) :
    ∑ p ∈ pool, (hits p).card =
      ∑ a ∈ marks, (pool.filter fun p => a ∈ hits p).card := by
  have h (p : P) (hp : p ∈ pool) :
      (hits p).card = ∑ a ∈ marks, if a ∈ hits p then 1 else 0 := by
    rw [← card_filter]
    congr 1
    ext a
    exact (mem_filter.trans (and_iff_right_of_imp (fun x => within p hp x))).symm
  rw [sum_congr rfl h,sum_comm]
  exact sum_congr rfl fun a _ => (card_filter _ _).symm

/-- Removing the image of all surviving marks may kill the same block
many times. When fewer than half the blocks can remain at every placement,
the original number of marks obeys the lower bound below. -/
theorem deletion {P A B : Type*} [DecidableEq A] [DecidableEq B]
    (pool : Finset P) (marks : Finset A) (blocks : Finset B) (u k : ℕ)
    (hits : P → Finset A) (kill : P → A → B)
    (pop : pool.Nonempty) (within : ∀ p ∈ pool, hits p ⊆ marks)
    (upper : ∀ a ∈ marks, (pool.filter fun p => a ∈ hits p).card * u^2 ≤
      pool.card * (2*k^2))
    (after : ∀ p ∈ pool, 2*(blocks \ (hits p).image (kill p)).card ≤ blocks.card) :
    blocks.card * u^2 ≤ marks.card * (4*k^2) := by
  have many (p : P) (hp : p ∈ pool) : blocks.card ≤ 2*(hits p).card := by
    have b := after p hp
    have e := card_sdiff_add_card_inter blocks ((hits p).image (kill p))
    have i : (blocks ∩ (hits p).image (kill p)).card ≤ (hits p).card :=
      (card_le_card inter_subset_right).trans card_image_le
    omega
  have total := sum_le_sum many
  rw [sum_const,nsmul_eq_mul,Nat.cast_id,← mul_sum,incidence pool marks hits within] at total
  have budget := sum_le_sum upper
  rw [← sum_mul,sum_const,nsmul_eq_mul,Nat.cast_id] at budget
  apply Nat.le_of_mul_le_mul_left _ (card_pos.mpr pop)
  calc
    _ = (pool.card * blocks.card)*u^2 := by ring
    _ ≤ _ := Nat.mul_le_mul_right (u^2) total
    _ = 2*((∑ a ∈ marks, (pool.filter fun p => a ∈ hits p).card)*u^2) := by ring
    _ ≤ 2*(marks.card * (pool.card * (2*k^2))) := Nat.mul_le_mul_left _ budget
    _ = _ := by ring

/-- A fixed placement projects a physical pair to at most one mark.
Many physical pairs may project to the same mark. -/
theorem projected {A B : Type*} [DecidableEq B] (used : Finset A)
    (proj : A → B) (marks : Finset B) (c b : ℕ)
    (covered : marks ⊆ used.image proj) (bound : b ≤ marks.card * c) :
    b ≤ used.card * c :=
  bound.trans (Nat.mul_le_mul_right c ((card_le_card covered).trans card_image_le))

#print axioms last_bank
#print axioms incidence
#print axioms deletion
#print axioms projected

end PackingReview
