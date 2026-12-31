import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Linarith

/- Counting in a joint lift of the columns. Costs are unnormalized counts.
   The maps are evaluations of lifted functions on a coupled set of words. -/
namespace JointCost

open Module Finset

variable {F V E : Type*} [Field F] [AddCommGroup V] [Module F V]
  [AddCommGroup E] [Module F E] [FiniteDimensional F E] [DecidableEq E] {I : Type*} [Fintype I]

theorem activeRank (H : Submodule F V) (v : I → V)
    (contained : H ≤ Submodule.span F (Set.range v))
    (L : V →ₗ[F] E) (inj : Function.Injective (L.comp H.subtype)) :
    finrank F H ≤ Fintype.card {i // L (v i) ≠ 0} := by
  classical
  let w : {i // L (v i) ≠ 0} → E := fun i => L (v i.val)
  have sub : LinearMap.range (L.comp H.subtype) ≤ Submodule.span F (Set.range w) := by
    have h : Submodule.span F (Set.range v) ≤ (Submodule.span F (Set.range w)).comap L := by
      refine Submodule.span_le.mpr ?_
      rintro _ ⟨i, rfl⟩
      change L (v i) ∈ Submodule.span F (Set.range w)
      by_cases hi : L (v i) = 0
      · rw [hi]
        exact Submodule.zero_mem _
      exact Submodule.subset_span ⟨⟨i, hi⟩, rfl⟩
    rintro _ ⟨x, rfl⟩
    exact h (contained x.property)
  rw [← LinearMap.finrank_range_of_inj inj]
  exact (Submodule.finrank_mono sub).trans (finrank_range_le_card w)

variable {X R : Type*} [Fintype X] [Fintype R]

/-- A small column of support A is visible only at tuples meeting A.
    On a large column the cap by the whole domain suffices. -/
theorem coupled (H : Submodule F V) (v : I → V)
    (contained : H ≤ Submodule.span F (Set.range v))
    (L : X → V →ₗ[F] E) (inj : ∀ x, Function.Injective ((L x).comp H.subtype))
    (A : I → Finset X) (shift : R → X ≃ X)
    (hit : ∀ i, Fintype.card R * (A i).card ≤ Fintype.card X →
      ∀ x, L x (v i) ≠ 0 → ∃ r, shift r x ∈ A i) :
    Fintype.card X * finrank F H ≤
      ∑ i, min (Fintype.card X) (Fintype.card R * (A i).card) := by
  classical
  have one (x : X) : finrank F H ≤ ∑ i, if L x (v i) ≠ 0 then 1 else 0 := by
    rw [sum_boole]
    simpa only [Fintype.card_subtype, Nat.cast_id] using activeRank H v contained (L x) (inj x)
  have many (i : I) :
      (∑ x, if L x (v i) ≠ 0 then 1 else 0) ≤
      min (Fintype.card X) (Fintype.card R * (A i).card) := by
    rw [sum_boole, Nat.cast_id]
    have cap := card_le_univ (univ.filter fun x => L x (v i) ≠ 0)
    refine le_min cap ?_
    by_cases hi : Fintype.card R * (A i).card ≤ Fintype.card X
    · let B (r : R) := (A i).map (shift r).symm.toEmbedding
      have sub : (univ.filter fun x => L x (v i) ≠ 0) ⊆ univ.biUnion B := by
        intro x hx
        obtain ⟨r, hr⟩ := hit i hi x (mem_filter.mp hx).2
        refine mem_biUnion.mpr ⟨r, mem_univ _, mem_map.mpr ⟨shift r x, hr, ?_⟩⟩
        exact (shift r).symm_apply_apply x
      exact (card_le_card sub).trans (card_biUnion_le.trans (by simp [B]))
    · exact cap.trans (le_of_not_ge hi)
  calc
    _ = ∑ _x : X, finrank F H := by simp
    _ ≤ ∑ x, ∑ i, if L x (v i) ≠ 0 then 1 else 0 := sum_le_sum fun x _ => one x
    _ = ∑ i, ∑ x, if L x (v i) ≠ 0 then 1 else 0 := sum_comm
    _ ≤ _ := sum_le_sum fun i _ => many i

#print axioms activeRank
#print axioms coupled

end JointCost
