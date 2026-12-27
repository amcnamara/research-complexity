import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Image
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Pointwise spanning by translates implies the support/translate count.
   The character expansion bounding the number of basis vectors is separate. -/
namespace ShiftCover

variable {X I K : Type} [Fintype X] [Fintype I] [CommRing K] [DecidableEq K]

theorem supportBound (f : X → K) (nonzero : ∃ x, f x ≠ 0)
    (shift : I → Equiv.Perm X)
    (span : ∀ x z, f z ≠ 0 → ∃ c : I → K, f z = ∑ i, c i * f (shift i x)) :
    Fintype.card X ≤ Fintype.card I * (Finset.univ.filter (fun x => f x ≠ 0)).card := by
  classical
  obtain ⟨z, hz⟩ := nonzero
  let S := Finset.univ.filter (fun x => f x ≠ 0)
  let T : I → Finset X := fun i => S.image (shift i).symm
  have cv : (Finset.univ : Finset X) ⊆ Finset.univ.biUnion T := by
    intro x _
    obtain ⟨c, hc⟩ := span x z hz
    by_contra miss
    apply hz
    rw [hc]
    apply Finset.sum_eq_zero
    intro i hi
    have hzero : f (shift i x) = 0 := by
      by_contra hx
      apply miss
      exact Finset.mem_biUnion.mpr ⟨i, hi, Finset.mem_image.mpr
        ⟨shift i x, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hx⟩, (shift i).symm_apply_apply x⟩⟩
    rw [hzero, mul_zero]
  have sz : ∀ i, (T i).card = S.card := fun i =>
    Finset.card_image_of_injective _ (shift i).symm.injective
  calc
    Fintype.card X = (Finset.univ : Finset X).card := Finset.card_univ.symm
    _ ≤ (Finset.univ.biUnion T).card := Finset.card_le_card cv
    _ ≤ ∑ i, (T i).card := Finset.card_biUnion_le
    _ = _ := by simp [sz, S]

#print axioms supportBound
end ShiftCover
