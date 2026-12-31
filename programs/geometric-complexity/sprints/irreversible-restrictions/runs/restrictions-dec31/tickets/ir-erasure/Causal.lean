import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

open Module Submodule
namespace Causal

variable {V : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

open scoped Classical
/-- Each step reveals a free subspace, then requests one vector. -/
noncomputable def needed (S : Submodule ℝ V) : List (Submodule ℝ V × V) → ℕ
  | [] => 0
  | (U, x) :: xs =>
      (if x ∈ S ⊔ U then 0 else 1) +
        needed ((S ⊔ U) ⊔ span ℝ {x}) xs

/-- A common space B works if all requests can be met in order. -/
def works (S B : Submodule ℝ V) : List (Submodule ℝ V × V) → Prop
  | [] => True
  | (U, x) :: xs =>
      x ∈ (S ⊔ U) ⊔ B ∧ works ((S ⊔ U) ⊔ span ℝ {x}) B xs

theorem lower (S B : Submodule ℝ V) (xs : List (Submodule ℝ V × V))
    (ok : works S B xs) :
    needed S xs + finrank ℝ ↥(S ⊓ B) ≤ finrank ℝ B := by
  induction xs generalizing S with
  | nil =>
    simpa [needed] using (finrank_mono (show S ⊓ B ≤ B from inf_le_right))
  | cons xu xs ih =>
    obtain ⟨U,x⟩ := xu
    rw [works] at ok
    rw [needed]
    let W := S ⊔ U
    let T := W ⊔ span ℝ {x}
    have sub : S ≤ W := le_sup_left
    have inc : W ≤ T := le_sup_left
    have rec : needed T xs + finrank ℝ ↥(T ⊓ B) ≤ finrank ℝ B := ih T ok.2
    have mono := finrank_mono (inf_le_inf sub (le_refl B))
    have hT : T ≤ W ⊔ B :=
      sup_le le_sup_left ((span_singleton_le_iff_mem x (W ⊔ B)).mpr ok.1)
    have cap := finrank_mono (show T ⊔ B ≤ W ⊔ B from sup_le hT le_sup_right)
    have a := finrank_sup_add_finrank_inf_eq T B
    have b := finrank_sup_add_finrank_inf_eq W B
    change (if x ∈ W then 0 else 1) + needed T xs + _ ≤ _
    split
    · have := finrank_mono inc
      omega
    · rename_i hx
      have lt : finrank ℝ W < finrank ℝ T :=
        finrank_lt_finrank_of_lt ⟨inc, fun rev => hx (rev
          ((show span ℝ {x} ≤ T from le_sup_right)
            (subset_span (Set.mem_singleton x))))⟩
      omega

/-- Select the actual missed requests. Already available free inputs
    need not be added to the table B. -/
theorem upper (S B : Submodule ℝ V) (xs : List (Submodule ℝ V × V)) :
    ∃ T : Submodule ℝ V, B ≤ T ∧ works S T xs ∧
      finrank ℝ T ≤ finrank ℝ B + needed S xs := by
  induction xs generalizing S B with
  | nil => exact ⟨B, le_rfl, trivial, by simp [needed]⟩
  | cons xu xs ih =>
    obtain ⟨U,x⟩ := xu
    let W := S ⊔ U
    let D := W ⊔ span ℝ {x}
    by_cases hx : x ∈ W
    · obtain ⟨T, inc, ok, dim⟩ := ih D B
      refine ⟨T, inc, ?_, ?_⟩
      · rw [works]
        exact ⟨(show W ≤ W ⊔ T from le_sup_left) hx, ok⟩
      · simpa [needed, show x ∈ S ⊔ U from hx, D, W] using dim
    · let C := B ⊔ span ℝ {x}
      obtain ⟨T, inc, ok, dim⟩ := ih D C
      have into : span ℝ {x} ≤ T := le_trans le_sup_right inc
      refine ⟨T, le_trans le_sup_left inc, ?_, ?_⟩
      · rw [works]
        exact ⟨(show T ≤ W ⊔ T from le_sup_right)
          (into (subset_span (Set.mem_singleton x))), ok⟩
      · have nz : x ≠ 0 := fun e => hx (e.symm ▸ W.zero_mem)
        have h := finrank_sup_add_finrank_inf_eq B (span ℝ {x})
        rw [finrank_span_singleton nz] at h
        change finrank ℝ C + _ = _ at h
        rw [needed, if_neg hx]
        change finrank ℝ T ≤ finrank ℝ B + (1 + needed D xs)
        omega

#print axioms lower
#print axioms upper
end Causal
