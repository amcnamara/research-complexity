import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

/-! Payments for row spaces of restrictions. Ranks are over the reals. -/
namespace PairedRestrictions
open Module Submodule

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

noncomputable abbrev dim (P : Submodule ℝ V) := finrank ℝ P

/-- P is the old row space, E the new rows. C and Q are the spaces supported
on the old and enlarged sets of active indices. The first difference in the
conclusion counts rows independent even after the old coordinates are removed. -/
theorem fresh (P E C Q : Submodule ℝ V) (pc : P ≤ C) (cq : C ≤ Q) (eq : E ≤ Q) :
    dim E - dim (E ⊓ C) ≤ dim (P ⊔ E) - dim P ∧
    dim (P ⊔ E) - dim P ≤ (dim E - dim (E ⊓ C)) + (dim C - dim P) ∧
    dim E - dim (E ⊓ C) ≤ dim Q - dim C := by
  have e₁ := finrank_sup_add_finrank_inf_eq E P
  rw [sup_comm] at e₁
  have e₂ := finrank_sup_add_finrank_inf_eq E C
  have i := finrank_mono (inf_le_inf (le_refl E) pc)
  have s := finrank_mono (show P ⊔ E ≤ E ⊔ C from
    sup_le (pc.trans le_sup_right) le_sup_left)
  have t := finrank_mono (sup_le eq cq)
  have p := finrank_mono pc
  unfold dim
  omega

/-- If the image of E is already present modulo K, the entire rank
increment is in the kernel. -/
theorem sameImage (P E K : Submodule ℝ V) (old : E ≤ P ⊔ K) :
    dim (P ⊔ E) - dim P = dim ((P ⊔ E) ⊓ K) - dim (P ⊓ K) := by
  have h : P ⊔ (K ⊓ (P ⊔ E)) = P ⊔ E := by
    rw [← sup_inf_assoc_of_le K (show P ≤ P ⊔ E from le_sup_left)]
    exact inf_eq_right.mpr (sup_le le_sup_left old)
  have i : P ⊓ (K ⊓ (P ⊔ E)) = P ⊓ K := by
    rw [← inf_assoc]
    exact inf_eq_left.mpr (inf_le_left.trans le_sup_left)
  have a := finrank_sup_add_finrank_inf_eq P (K ⊓ (P ⊔ E))
  rw [h, i, inf_comm K] at a
  unfold dim
  omega

/-- Projected ranks add from below even inside a common coordinate threshold.
The old and new images must be disjoint modulo K. T can be any common upper
space. The application takes P, E and T already cut by the threshold. -/
theorem disjointImages (P E T K : Submodule ℝ V) (pt : P ≤ T) (et : E ≤ T)
    (indep : (P ⊔ K) ⊓ E ≤ K) :
    dim P + dim E + dim (T ⊓ K) ≤ dim T + dim (P ⊓ K) + dim (E ⊓ K) := by
  have h : (P ⊔ (T ⊓ K)) ⊓ E = E ⊓ K := by
    apply le_antisymm
    · exact le_inf inf_le_right ((inf_le_inf (sup_le_sup_left inf_le_right P)
        (le_refl E)).trans indep)
    · exact le_inf ((le_inf (inf_le_left.trans et) inf_le_right).trans le_sup_right)
        inf_le_left
  have i : P ⊓ (T ⊓ K) = P ⊓ K := by rw [← inf_assoc, inf_eq_left.mpr pt]
  have a := finrank_sup_add_finrank_inf_eq P (T ⊓ K)
  have b := finrank_sup_add_finrank_inf_eq (P ⊔ (T ⊓ K)) E
  have c := finrank_mono (sup_le (sup_le pt (inf_le_left (b := K))) et)
  rw [i] at a
  rw [h] at b
  unfold dim
  omega

#print axioms fresh
#print axioms sameImage
#print axioms disjointImages
end PairedRestrictions
