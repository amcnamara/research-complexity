import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Max

namespace Identified

open Finset

/-- For each first vertex v, use a subset of its later neighbors. -/
theorem cliqueBound {α : Type} [LinearOrder α]
    (B : Finset (Finset α)) (V : Finset α) (later : α → Finset α)
    (s d : ℕ)
    (degree : ∀ v ∈ V, (later v).card ≤ d)
    (vertices : ∀ S ∈ B, S ⊆ V)
    (clique : ∀ S ∈ B, ∀ v ∈ S, ∀ w ∈ S, v < w → w ∈ later v)
    (width : ∀ S ∈ B, S.card ≤ s) :
    B.card ≤ 1 + V.card * ∑ j ∈ range s, d.choose j := by
  let C (v : α) (j : ℕ) :=
    ((later v).powersetCard j).image (fun T => insert v T)
  let U (v : α) := (range s).biUnion (C v)
  have cover : B ⊆ insert ∅ (V.biUnion U) := by
    intro S hS
    by_cases empty : S = ∅
    · exact mem_insert.mpr (Or.inl empty)
    have ne := nonempty_iff_ne_empty.mpr empty
    let v := S.min' ne
    have hv : v ∈ S := min'_mem S ne
    apply mem_insert.mpr
    refine Or.inr (mem_biUnion.mpr ⟨v, vertices S hS hv, ?_⟩)
    have hcard : (S.erase v).card < s :=
      lt_of_lt_of_le (card_erase_lt_of_mem hv) (width S hS)
    refine mem_biUnion.mpr ⟨_, mem_range.mpr hcard, ?_⟩
    refine mem_image.mpr ⟨S.erase v, mem_powersetCard.mpr ⟨?_, rfl⟩, insert_erase hv⟩
    intro w h
    obtain ⟨hne, hw⟩ := mem_erase.mp h
    exact clique S hS v hv w hw (lt_of_le_of_ne (min'_le S w hw) (Ne.symm hne))
  have single (v : α) (hv : v ∈ V) :
      (U v).card ≤ ∑ j ∈ range s, d.choose j := by
    refine card_biUnion_le.trans (sum_le_sum ?_)
    intro j _
    exact card_image_le.trans ((card_powersetCard j (later v)).le.trans
      (Nat.choose_le_choose j (degree v hv)))
  have total : (V.biUnion U).card ≤ V.card * ∑ j ∈ range s, d.choose j := by
    refine card_biUnion_le.trans ?_
    simpa only [sum_const, nsmul_eq_mul, Nat.cast_id] using sum_le_sum single
  exact (card_le_card cover).trans ((card_insert_le _ _).trans
    (by rw [Nat.add_comm 1]; exact Nat.add_le_add_right total 1))

#print axioms cliqueBound

end Identified
