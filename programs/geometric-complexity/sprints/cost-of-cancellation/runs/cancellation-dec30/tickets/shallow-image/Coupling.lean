import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic

namespace SignedBlocks
open Module Submodule

/-- Preserve all active row sums and one detected output coordinate
    using at most h+1 blocks. X is the span of the active column data. -/
theorem compress {ι X : Type} [Fintype ι]
    [AddCommGroup X] [Module ℝ X] [FiniteDimensional ℝ X]
    (row : ι → X) (score : ι → ℝ) (zero : ∑ i, row i = 0)
    (detected : ∑ i, score i ≠ 0) :
    ∃ (κ : Type) (_ : Fintype κ) (a : κ → ι) (c : κ → ℝ),
      Function.Injective a ∧ Fintype.card κ ≤ finrank ℝ X + 1 ∧
      ∑ i, c i • row (a i) = 0 ∧ ∑ i, c i * score (a i) ≠ 0 := by
  classical
  let v : ι → X × ℝ := fun i => (row i, score i)
  obtain ⟨κ, a, ha, hspan, hind⟩ := exists_linearIndependent' ℝ v
  letI := Fintype.ofInjective a ha
  have bound := hind.fintype_card_le_finrank
  rw [Module.finrank_prod, Module.finrank_self] at bound
  have hs : ∑ i, v i ∈ span ℝ (Set.range (v ∘ a)) := by
    rw [hspan]
    exact Submodule.sum_mem _ (fun i _ => subset_span (Set.mem_range_self i))
  obtain ⟨c, eq⟩ := (mem_span_range_iff_exists_fun ℝ).mp hs
  refine ⟨κ, inferInstance, a, c, ha, bound, ?_, ?_⟩
  · have e := congrArg Prod.fst eq
    simpa [v, Prod.fst_sum, zero] using e
  · have e := congrArg Prod.snd eq
    simp [v, Prod.snd_sum] at e
    exact e.trans_ne detected

#print axioms compress
end SignedBlocks
