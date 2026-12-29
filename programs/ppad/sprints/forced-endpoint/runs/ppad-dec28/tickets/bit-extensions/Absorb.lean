import Mathlib.Algebra.Ring.Nat
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Push

/-!
A finite additive group W of masks, supported on blocks P. It suffices to
assume that the support of u+v is contained in the union of the supports
and that the support of u is contained in that of u+v together with v.
No basis or choice of pivots is needed. The application uses addition of
binary characters and groups the two lifted coordinates of each raw bit.
-/
namespace Absorb
open Finset
variable {W P : Type*} [AddGroup W] [Fintype W] [DecidableEq P]
variable (s : W → Finset P)

def inside (B : Finset P) : Finset W := univ.filter fun w => s w ⊆ B

variable (cover : ∀ u v, s (u + v) ⊆ s u ∪ s v)
variable (recover : ∀ u v, s u ⊆ s (u + v) ∪ s v)
include cover recover

theorem twice (B : Finset P) (u : W) (hu : ¬s u ⊆ B) :
    2 * (inside s B).card ≤ (inside s (B ∪ s u)).card := by
  classical
  let shift : W ↪ W := ⟨fun v => u + v, fun _ _ h => add_left_cancel h⟩
  have dis : Disjoint (inside s B) ((inside s B).map shift) := by
    rw [disjoint_left]
    intro w h₁ h₂
    obtain ⟨v, hv, rfl⟩ := mem_map.mp h₂
    apply hu
    exact (recover u v).trans
      (union_subset (mem_filter.mp h₁).2 (mem_filter.mp hv).2)
  have sub : inside s B ∪ (inside s B).map shift ⊆ inside s (B ∪ s u) := by
    intro w hw
    refine mem_filter.mpr ⟨mem_univ _, ?_⟩
    rcases mem_union.mp hw with h | h
    · exact (mem_filter.mp h).2.trans subset_union_left
    · obtain ⟨v, hv, rfl⟩ := mem_map.mp h
      exact (cover u v).trans
        (union_subset subset_union_right ((mem_filter.mp hv).2.trans subset_union_left))
  have c := card_le_card sub
  rwa [card_union_of_disjoint dis, card_map, ← two_mul] at c

theorem aux (k : ℕ) (b : ℕ) (B : Finset P)
    (hc : Fintype.card W ≤ 2^b * (inside s B).card) :
    ∃ T : Finset P, T.card ≤ B.card + b*k ∧
      ∀ w : W, (s w \ T).card ≤ k → s w ⊆ T := by
  induction b generalizing B with
  | zero =>
    simp only [pow_zero, one_mul] at hc
    have hall : inside s B = univ := eq_of_subset_of_card_le
      (subset_univ _) (by simpa only [card_univ] using hc)
    refine ⟨B, by simp, fun w _ => ?_⟩
    have h : w ∈ inside s B := by rw [hall]; exact mem_univ _
    exact (mem_filter.mp h).2
  | succ b ih =>
    by_cases stop : ∀ w : W, (s w \ B).card ≤ k → s w ⊆ B
    · exact ⟨B, Nat.le_add_right _ _, stop⟩
    push_neg at stop
    obtain ⟨u, hu, hn⟩ := stop
    rw [pow_succ, mul_assoc] at hc
    obtain ⟨T, hT, done⟩ := ih (B ∪ s u)
      (hc.trans (Nat.mul_le_mul_left _ (twice s cover recover B u hn)))
    have hh : (B ∪ s u).card ≤ B.card + k := by
      have he : B ∪ s u = B ∪ (s u \ B) := by
        ext p
        simp only [mem_union, mem_sdiff]
        by_cases hp : p ∈ B <;> simp [hp]
      rw [he]
      exact (card_union_le _ _).trans (Nat.add_le_add_left hu _)
    refine ⟨T, ?_, done⟩
    rw [Nat.succ_mul]
    omega

theorem gap (h0 : s 0 = ∅) (r k : ℕ) (rank : Fintype.card W ≤ 2^r) :
    ∃ T : Finset P, T.card ≤ r*k ∧
      ∀ w : W, (s w \ T).card ≤ k → s w ⊆ T := by
  have one : 1 ≤ (inside s ∅).card :=
    card_pos.mpr ⟨0, mem_filter.mpr ⟨mem_univ _, by simp [h0]⟩⟩
  have bound : Fintype.card W ≤ 2^r * (inside s ∅).card :=
    rank.trans (by simpa only [mul_one] using Nat.mul_le_mul_left (2^r) one)
  simpa only [card_empty, zero_add] using aux s cover recover k r ∅ bound

#print axioms twice
#print axioms gap
end Absorb
