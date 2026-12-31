import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Finset.Card

/-! Dimension loss for the images of the non-anchor basis elements.
The pencil argument producing the common intersections is separate. -/
namespace MaskObservation
open Module Submodule

variable {ι F V : Type*} [Field F] [AddCommGroup V] [Module F V]
  [FiniteDimensional F V]

/-- Each image meeting the anchor costs at least t dimensions of overlap
even if different images use different subspaces of the anchor. -/
theorem spread (B : Submodule F V) (Y : ι → Submodule F V)
    (r t : ℕ) (hB : finrank F B ≤ r)
    (hY : ∀ i, finrank F (Y i) ≤ r)
    (hI : ∀ i, t ≤ finrank F (Y i ⊓ B : Submodule F V)) (s : Finset ι) :
    finrank F (B ⊔ ⨆ i ∈ s, Y i : Submodule F V) + s.card * t ≤
      r + s.card * r := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    have hzero : (⨆ i ∈ (∅ : Finset ι), Y i : Submodule F V) = ⊥ := by
      apply bot_unique
      exact iSup₂_le fun i hi => by simp at hi
    rw [hzero, sup_bot_eq]
    simpa using hB
  | @insert i s hi ih =>
    rw [Finset.iSup_insert, Finset.card_insert_of_not_mem hi,
        sup_left_comm, add_mul, add_mul, one_mul, one_mul]
    let Z : Submodule F V := B ⊔ ⨆ j ∈ s, Y j
    have hle : B ≤ Z := le_sup_left
    have hdim := Submodule.finrank_sup_add_finrank_inf_eq (Y i) Z
    have hlow := (hI i).trans
      (Submodule.finrank_mono (inf_le_inf_left (Y i) hle))
    have hu := hY i
    dsimp [Z] at hdim hlow
    omega

/-- A spanning family above the threshold cannot have even one
dimension of overlap with the anchor in every other image. -/
theorem noCommonLoss (B : Submodule F V) (Y : ι → Submodule F V)
    (r : ℕ) (hB : finrank F B ≤ r)
    (hY : ∀ i, finrank F (Y i) ≤ r) (s : Finset ι)
    (hspan : (B ⊔ ⨆ i ∈ s, Y i : Submodule F V) = ⊤)
    (hlarge : r + s.card * r < finrank F V + s.card) :
    ¬ (∀ i, 1 ≤ finrank F (Y i ⊓ B : Submodule F V)) := by
  intro hint
  have h := spread B Y r 1 hB hY hint s
  rw [hspan, finrank_top, mul_one] at h
  exact (not_le.mpr hlarge) h

#print axioms spread
#print axioms noCommonLoss
end MaskObservation
