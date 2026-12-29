import Mathlib

namespace NewRows

open Submodule
variable {K V Y ι : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup Y] [Module K Y] [FiniteDimensional K V] [Finite V]

/-- If no new source charge is obtained, the current strip is generated
    by a bounded number of projected directions from this time alone. -/
theorem sparse (P : V →ₗ[K] Y) (U : Subspace K V) (A : ι → Subspace K V)
    (earlier : ι → Prop) (zero : ∀ i, earlier i → A i ≤ LinearMap.ker P)
    {x : V} (h : x ∈ ⨆ i, U ⊓ A i) :
    ∃ T : Finset V, T.card ≤ Module.finrank K U ∧
      (∀ v ∈ T, P v = 0 ∨ ∃ i, ¬ earlier i ∧ v ∈ A i) ∧
      P x ∈ span K (P '' (T : Set V)) := by
  classical
  let S := ⋃ i, (↑(U ⊓ A i) : Set V)
  have hspan : (⨆ i, U ⊓ A i) ≤ span K S := by
    apply iSup_le
    intro i v hv
    exact subset_span (Set.mem_iUnion.mpr ⟨i, hv⟩)
  have small : span K S ≤ U := by
    apply span_le.mpr
    intro v hv
    obtain ⟨i, hi⟩ := Set.mem_iUnion.mp hv
    exact hi.1
  obtain ⟨B, sub, same, lin⟩ := exists_linearIndependent K S
  letI := Fintype.ofFinite B
  refine ⟨B.toFinset, ?_, ?_, ?_⟩
  · rw [← finrank_span_set_eq_card (R := K) (s := B) lin, same]
    exact Submodule.finrank_mono small
  · intro v hv
    obtain ⟨i, hi⟩ := Set.mem_iUnion.mp (sub (Set.mem_toFinset.mp hv))
    by_cases e : earlier i
    · exact Or.inl (zero i e hi.2)
    · exact Or.inr ⟨i, e, hi.2⟩
  · rw [Set.coe_toFinset, ← Submodule.map_span, same]
    exact ⟨x, hspan h, rfl⟩

/-- If each bad design has many failing single switches for some fixed
    basis, repeated independent switches expose that basis simultaneously.
    The test may count extra failures on designs having no such basis. -/
theorem expose {D Z : Type*} [Fintype D] [Fintype Z] (r : ℕ)
    (bad : Finset D) (fails : D → Finset Z)
    (test : D → Finset (Fin r → Z))
    (m : ℕ) (many : ∀ d ∈ bad, m ≤ (fails d).card)
    (detect : ∀ d ∈ bad, ∀ z : Fin r → Z, (∀ i, z i ∈ fails d) → z ∈ test d) :
    bad.card * m^r ≤ ∑ d, (test d).card := by
  classical
  have bound (d : D) (hd : d ∈ bad) : m^r ≤ (test d).card := by
    let f : (Fin r → ↥(fails d)) → ↥(test d) :=
      fun z => ⟨fun i => z i, detect d hd _ (fun i => (z i).property)⟩
    have inj : Function.Injective f := by
      intro x y eq
      funext i
      exact Subtype.ext (congrFun (congrArg Subtype.val eq) i)
    have cnt := Fintype.card_le_of_injective _ inj
    simp only [Fintype.card_fun, Fintype.card_fin, Fintype.card_coe] at cnt
    exact (Nat.pow_le_pow_left (many d hd) _).trans cnt
  calc
    _ = ∑ _d ∈ bad, m^r := by simp
    _ ≤ ∑ d ∈ bad, (test d).card := Finset.sum_le_sum bound
    _ ≤ _ := Finset.sum_le_sum_of_subset (Finset.subset_univ _)

#print axioms sparse
#print axioms expose
end NewRows
