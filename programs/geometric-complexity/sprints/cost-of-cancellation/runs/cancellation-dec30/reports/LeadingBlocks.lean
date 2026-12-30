import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace RemainingSlopes
open Module

variable {V X : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup X] [Module ℝ X]

/-- A vector whose blocks lie in the chosen spaces vanishes if every block
    avoids the corresponding leading image, even with correlated errors. -/
theorem avoid {n : ℕ} (W : Submodule ℝ (Fin n → V)) (P : Fin n → Submodule ℝ V)
    (sep : ∀ i (v : Fin n → V), v ∈ W → (∀ j : Fin n, j.val < i.val → v j = 0) →
      v i ∈ P i → v i = 0)
    (v : Fin n → V) (hv : v ∈ W) (hp : ∀ i, v i ∈ P i) : v = 0 := by
  have main : ∀ k : ℕ, ∀ i : Fin n, i.val = k → v i = 0 := by
    intro k
    induction k using Nat.strong_induction_on with
    | h k ih =>
      intro i hi
      apply sep i v hv _ (hp i)
      intro j hj
      exact ih j.val (hi ▸ hj) j rfl
  exact funext fun i => main i.val i rfl

variable [FiniteDimensional ℝ X]

/-- Intersecting both spaces with the same prefix kernel can increase
    the smaller dimension by at most the original dimension difference. -/
theorem restrictGrowth (U W K : Submodule ℝ X) (h : U ≤ W) :
    finrank ℝ (W ⊓ K : Submodule ℝ X) + finrank ℝ U ≤
    finrank ℝ (U ⊓ K : Submodule ℝ X) + finrank ℝ W := by
  have a := Submodule.finrank_sup_add_finrank_inf_eq U K
  have b := Submodule.finrank_sup_add_finrank_inf_eq W K
  have c := Submodule.finrank_mono (sup_le_sup_right h K)
  omega

#print axioms avoid
#print axioms restrictGrowth




theorem imageGrowth (U W : Submodule ℝ X) (h : U ≤ W) (π : X →ₗ[ℝ] V) :
    finrank ℝ (W.map π) + finrank ℝ U ≤ finrank ℝ (U.map π) + finrank ℝ W := by
  obtain ⟨C, hc⟩ := U.exists_isCompl
  let Y := C ⊓ W
  have ds : Disjoint U Y := hc.disjoint.mono_right inf_le_left
  have eq : U ⊔ Y = W := by
    apply le_antisymm (sup_le h inf_le_right)
    intro x hx
    have hx' : x ∈ U ⊔ C := by rw [hc.sup_eq_top]; exact Submodule.mem_top
    obtain ⟨a, ha, b, hb, hab⟩ := Submodule.mem_sup.mp hx'
    apply Submodule.mem_sup.mpr
    refine ⟨a, ha, b, ⟨hb, ?_⟩, hab⟩
    have hb' : a + b ∈ W := hab.symm ▸ hx
    exact (W.add_mem_iff_right (h ha)).mp hb'
  have a := Submodule.finrank_sup_add_finrank_inf_eq U Y
  rw [ds.eq_bot, finrank_bot, eq] at a
  have b := Submodule.finrank_add_le_finrank_add_finrank (U.map π) (Y.map π)
  rw [← Submodule.map_sup, eq] at b
  have c := Submodule.finrank_map_le π Y
  omega

/-- Projection on a single block after imposing all prior zeros. -/
theorem leadingGrowth (U R K : Submodule ℝ X) (π : X →ₗ[ℝ] V) :
    finrank ℝ (((U ⊔ R) ⊓ K : Submodule ℝ X).map π) ≤
    finrank ℝ ((U ⊓ K : Submodule ℝ X).map π) + finrank ℝ R := by
  have h : U ≤ U ⊔ R := le_sup_left
  have a := restrictGrowth _ _ K h
  have b := imageGrowth _ _ (inf_le_inf h (le_refl K)) π
  have c := Submodule.finrank_add_le_finrank_add_finrank U R
  omega

#print axioms imageGrowth
#print axioms leadingGrowth

end RemainingSlopes
