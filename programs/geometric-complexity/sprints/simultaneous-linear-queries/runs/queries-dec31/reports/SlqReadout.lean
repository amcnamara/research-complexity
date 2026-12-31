import SlqPatch
import SlqWindow

/- Once the residual blocks are independent off the patch, even
   cancellations between different requests obey the chosen readout. -/
namespace SlqReadout
open Finset SampleRegion
variable {Q C V Z : Type} [DecidableEq Q] [DecidableEq C]
    [AddCommGroup V] [Module ℝ V] [AddCommGroup Z] [Module ℝ Z]

theorem collective (S : Q → Finset C) (R : Finset C) (A B : Finset Q) (k : ℕ)
    (coeff : Q → Z →ₗ[ℝ] (C → ℝ)) (target : Q → Z →ₗ[ℝ] V)
    (supp : ∀ a z i, i ∉ S a → coeff a z i = 0)
    (D : (C → ℝ) →ₗ[ℝ] V)
    (ok : ∀ a ∈ A, ∀ z, D (coeff a z) = target a z)
    (indep : ∀ J : Finset Q, Disjoint A J → J.card ≤ k →
      ∀ v : Q → Z, (∀ i, i ∉ cells S R A → (∑ a ∈ J, coeff a (v a)) i = 0) →
        ∀ a ∈ J, v a = 0)
    (small : B.card ≤ k) (v : Q → Z)
    (localSum : ∀ i, i ∉ R → (∑ a ∈ B, coeff a (v a)) i = 0) :
    D (∑ a ∈ B, coeff a (v a)) = ∑ a ∈ B, target a (v a) := by
  have zero : ∀ a ∈ B \ A, v a = 0 := by
    apply indep _ (disjoint_left.mpr fun _ ha hb => (mem_sdiff.mp hb).2 ha)
      ((card_le_card sdiff_subset).trans small) v
    intro i hi
    have h : i ∉ R := fun h => hi (mem_union_left _ h)
    rw [sum_apply]
    rw [sum_subset (sdiff_subset : B \ A ⊆ B)]
    · simpa [sum_apply] using localSum i h
    · intro a ha hn
      have hA : a ∈ A := by
        by_contra h'
        exact hn (mem_sdiff.mpr ⟨ha,h'⟩)
      exact supp a (v a) i (fun hs => hi (mem_union_right _ (mem_biUnion.mpr ⟨a,hA,hs⟩)))
  rw [map_sum]
  apply sum_congr rfl
  intro a ha
  by_cases hx : a ∈ A
  · exact ok a hx _
  · simp [zero a (mem_sdiff.mpr ⟨ha,hx⟩)]

#print axioms collective
end SlqReadout
