import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Finset Submodule

namespace PrefixTrace

variable {F E I : Type*} [Field F] [AddCommGroup E] [Module F E] [LinearOrder I]
    (v : I → E) (U : I → Submodule F E)

/-- A label belongs to the trace if its vector is in its subspace.
    Mark a trace entry only when it adds rank. -/
def pivot (i : I) : Prop :=
  v i ∈ U i ∧ v i ∉ span F (v '' {j | j < i ∧ v j ∈ U j})

theorem independent :
    LinearIndependent F (fun i : {i // pivot v U i} => v i.val) := by
  classical
  rw [linearIndependent_iff']
  intro s f eq i hi
  by_contra hn
  let T := s.filter (fun j => f j ≠ 0)
  have nt : T.Nonempty := ⟨i, mem_filter.mpr ⟨hi, hn⟩⟩
  let k := T.max' nt
  have hk : k ∈ T := T.max'_mem nt
  have fk := (mem_filter.mp hk).2
  have sum0 : ∑ j ∈ T, f j • v j.val = 0 := by
    rw [show (∑ j ∈ T, f j • v j.val) = ∑ j ∈ s, f j • v j.val from
      sum_subset (filter_subset _ _) (by
        intro j hj hj'
        have : f j = 0 := by
          by_contra h
          exact hj' (mem_filter.mpr ⟨hj, h⟩)
        rw [this, zero_smul])]
    exact eq
  apply k.property.2
  let W := span F (v '' {j | j < k.val ∧ v j ∈ U j})
  have earlier : ∑ j ∈ T.erase k, f j • v j.val ∈ W := by
    refine W.sum_mem ?_
    intro j hj
    obtain ⟨ne, mem⟩ := mem_erase.mp hj
    have lt : j < k := lt_of_le_of_ne (le_max' _ _ mem) ne
    exact W.smul_mem _ (subset_span ⟨j.val, ⟨lt, j.property.1⟩, rfl⟩)
  rw [← add_sum_erase T _ hk] at sum0
  have sm : f k • v k.val ∈ W := (eq_neg_of_add_eq_zero_left sum0).symm ▸ W.neg_mem earlier
  simpa [smul_smul, fk] using W.smul_mem (f k)⁻¹ sm

theorem reconstruct [WellFoundedLT I] (V : I → Submodule F E)
    (hu : Monotone U) (hv : Monotone V) (same : ∀ i, pivot v U i ↔ pivot v V i) :
    ∀ i, v i ∈ U i ↔ v i ∈ V i := by
  intro i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    constructor
    · intro hi
      by_contra hn
      apply hn
      apply ((same i).mp ⟨hi, ?_⟩).1
      intro h
      refine hn (span_le.mpr ?_ h)
      rintro _ ⟨j, ⟨lt, hj⟩, rfl⟩
      exact hv lt.le ((ih j lt).mp hj)
    · intro hi
      by_contra hn
      apply hn
      apply ((same i).mpr ⟨hi, ?_⟩).1
      intro h
      refine hn (span_le.mpr ?_ h)
      rintro _ ⟨j, ⟨lt, hj⟩, rfl⟩
      exact hu lt.le ((ih j lt).mpr hj)

/-- Intersections let a single maximizing set certify all the
    one-sided inequalities on its own coordinates. -/
theorem restricted {J R : Type*} [DecidableEq J] [LinearOrder R] [CommRing R] [IsStrictOrderedRing R] (G : Set (Finset J))
    (cap : ∀ S ∈ G, ∀ T ∈ G, S ∩ T ∈ G) (x : J → R)
    {S : Finset J} (hs : S ∈ G) (best : ∀ A ∈ G, ∑ j ∈ A, x j ≤ ∑ j ∈ S, x j)
    {T : Finset J} (ht : T ∈ G) : 0 ≤ ∑ j ∈ S \ T, x j := by
  have h := best _ (cap _ hs _ ht)
  have diff : S \ T = S \ (S ∩ T) := by
    ext j
    simp only [mem_sdiff, mem_inter]
    tauto
  rw [diff]
  have total := sum_sdiff (f := x) (inter_subset_left (s₁ := S) (s₂ := T))
  linarith

#print axioms restricted
#print axioms independent
#print axioms reconstruct

end PrefixTrace
