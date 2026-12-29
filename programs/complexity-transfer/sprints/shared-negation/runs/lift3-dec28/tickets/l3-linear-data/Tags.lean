import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.SymmDiff
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
For one physical name, bound the number of endpoints served when every
small family has a common reference giving very few comparison outcomes.
-/
namespace LinearData
open Finset
open scoped symmDiff

variable {ι : Type} [DecidableEq ι]

/-- Local separation. On any small set of flips there are r labels.
Within a label compare a left value strictly below a right value, while
every cross has the reverse order. The functions may depend on the set. -/
def comparisons (A : Finset (Finset ι)) (d r : ℕ) : Prop :=
  ∀ B ⊆ A, (B.biUnion id).card ≤ d →
    ∃ (f : Finset ι → ℕ) (p q : Finset ι → ℤ),
      (∀ s ∈ B, f s < r ∧ p s < q s) ∧
      (∀ s ∈ B, ∀ t ∈ B, f s = f t → s ≠ t → q t ≤ p s)

theorem local_bound {A : Finset (Finset ι)} {d h r : ℕ}
    (size : ∀ s ∈ A, s.card ≤ h) (room : (r + 1)*h ≤ d)
    (sep : comparisons A d r) : A.card ≤ r := by
  by_contra! big
  obtain ⟨B, hBA, hB⟩ := exists_subset_card_eq big
  have sm : (B.biUnion id).card ≤ d := by
    apply (card_biUnion_le_card_mul B id h (fun s hs => size s (hBA hs))).trans
    rwa [hB]
  obtain ⟨f, p, q, diag, cross⟩ := sep B hBA sm
  have bd : B.card ≤ (range r).card := by
    apply card_le_card_of_injOn f (fun s hs => mem_range.mpr (diag s hs).1)
    intro s hs t ht eq
    by_contra ne
    have s1 := (diag s hs).2
    have t1 := (diag t ht).2
    have s2 := cross s hs t ht eq ne
    have t2 := cross t ht s hs eq.symm (Ne.symm ne)
    omega
  rw [card_range] at bd
  omega

def flips (F : Finset (Finset ι)) (I C : Finset ι) (h j : ℕ) :=
  (I.powersetCard h).filter (fun S => C ∆ S ∈ F ∧ (C ∩ S).card = j)

theorem density {F : Finset (Finset ι)} {Y I : Finset ι} {d r h : ℕ}
    (inY : F ⊆ Y.powerset) (sub : I ⊆ Y)
    (room : (r+1)*h ≤ d)
    (sep : ∀ C ∈ Y.powerset, ∀ j ∈ range (h+1), comparisons (flips F I C h j) d r) :
    F.card * Nat.choose I.card h ≤ 2^Y.card * ((h+1)*r) := by
  let fam := fun C => (range (h+1)).biUnion fun j =>
    (flips F I C h j).image fun S => (C ∆ S, S)
  have cover : F ×ˢ I.powersetCard h ⊆ Y.powerset.biUnion fam := by
    rintro ⟨A, S⟩ hAS
    obtain ⟨hA, hS⟩ := mem_product.mp hAS
    have ha := mem_powerset.mp (inY hA)
    obtain ⟨hs, eqs⟩ := mem_powersetCard.mp hS
    let C := A ∆ S
    have hc : C ⊆ Y := by
      intro i hi
      rcases mem_symmDiff.mp hi with h | h
      · exact ha h.1
      · exact sub (hs h.1)
    have undo : C ∆ S = A := symmDiff_symmDiff_cancel_right S A
    have lt : (C ∩ S).card < h + 1 := by
      have : (C ∩ S).card ≤ S.card := card_le_card inter_subset_right
      exact Nat.lt_succ_of_le (this.trans eqs.le)
    refine mem_biUnion.mpr ⟨C, mem_powerset.mpr hc, ?_⟩
    refine mem_biUnion.mpr ⟨_, mem_range.mpr lt, mem_image.mpr ⟨S, ?_, ?_⟩⟩
    · exact mem_filter.mpr ⟨hS, undo.symm ▸ hA, rfl⟩
    · exact Prod.ext undo rfl
  rw [← card_powersetCard, ← card_product, ← card_powerset]
  apply (card_le_card cover).trans
  apply card_biUnion_le_card_mul
  intro C hC
  unfold fam
  apply (card_biUnion_le_card_mul _ _ r ?_).trans
  · rw [card_range]
  intro j hj
  apply card_image_le.trans
  refine local_bound ?_ room (sep C hC j hj)
  intro S hS
  exact (mem_powersetCard.mp (mem_filter.mp hS).1).2.le

#print axioms local_bound
#print axioms density

end LinearData
