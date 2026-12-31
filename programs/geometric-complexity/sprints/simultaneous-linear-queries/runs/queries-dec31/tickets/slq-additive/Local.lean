import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Real contraction argument for one piece of a split decoder.
The hypothesis hmax prohibits extending the chosen r columns at *any* test point.
Only the chosen r maps need have rank at most p. -/

namespace AdditiveQueries

open Filter Module
open scoped Topology

variable {X Z I : Type*} [AddCommGroup X] [Module ℝ X]
  [NormedAddCommGroup Z] [NormedSpace ℝ Z] [FiniteDimensional ℝ Z]

private theorem sumBound {r p : ℕ} (S : Fin r → Submodule ℝ Z)
    (hp : ∀ j, finrank ℝ (S j) ≤ p) (s : Finset (Fin r)) :
    finrank ℝ (⨆ j ∈ s, S j : Submodule ℝ Z) ≤ s.card * p := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert j s hj ih =>
    rw [Finset.card_insert_of_not_mem hj, add_comm, add_mul, one_mul, Finset.iSup_insert]
    exact (Submodule.finrank_add_le_finrank_add_finrank _ _).trans (Nat.add_le_add (hp j) ih)

theorem contraction {r p : ℕ} (F : I → X →ₗ[ℝ] Z) (J : Fin r → I) (z : X)
    (hz : LinearIndependent ℝ (fun j => F (J j) z))
    (hmax : ∀ (x : X) (i : I),
      ¬ LinearIndependent ℝ (Fin.cons (F i x) (fun j => F (J j) x) : Fin (r+1) → Z))
    (hp : ∀ j, finrank ℝ (LinearMap.range (F (J j))) ≤ p) :
    finrank ℝ (⨆ i, LinearMap.range (F i) : Submodule ℝ Z) ≤ r * p := by
  let S := ⨆ j, LinearMap.range (F (J j))
  have hS : finrank ℝ S ≤ r * p := by
    have huniv := sumBound (fun j => LinearMap.range (F (J j))) hp Finset.univ
    rw [Finset.card_univ, Fintype.card_fin] at huniv
    refine le_trans (Submodule.finrank_mono ?_) huniv
    exact iSup_le fun j => le_iSup_of_le j (le_iSup_of_le (Finset.mem_univ _) le_rfl)
  have inside (x : X) (i : I) (hx : LinearIndependent ℝ (fun j => F (J j) x)) :
      F i x ∈ S := by
    have hmem : F i x ∈ Submodule.span ℝ (Set.range (fun j => F (J j) x)) := by
      apply Classical.byContradiction
      intro hn
      exact hmax x i (hx.fin_cons hn)
    refine (Submodule.span_le.mpr ?_ : Submodule.span ℝ
      (Set.range (fun j => F (J j) x)) ≤ S) hmem
    rintro _ ⟨j, rfl⟩
    exact (le_iSup (fun l => LinearMap.range (F (J l))) j) ⟨x, rfl⟩
  refine le_trans (Submodule.finrank_mono ?_) hS
  refine iSup_le fun i => ?_
  rintro _ ⟨y, rfl⟩
  have ht : Tendsto (fun t : ℝ => fun j => F (J j) (z + t • y)) (𝓝[≠] 0)
      (𝓝 (fun j => F (J j) z)) := by
    apply tendsto_pi_nhds.mpr
    intro j
    simpa using ((continuous_const.add (continuous_id.smul continuous_const) :
      Continuous (fun t : ℝ => F (J j) z + t • F (J j) y)).continuousAt (x := 0)).tendsto.mono_left
        (nhdsWithin_le_nhds (s := {(0 : ℝ)}ᶜ))
  obtain ⟨t, hit, ht0⟩ := ((ht.eventually hz.eventually).and self_mem_nhdsWithin).exists
  have hdiff := S.sub_mem (inside (z + t • y) i hit) (inside z i hz)
  rw [map_add, map_smul, add_sub_cancel_left] at hdiff
  exact (S.smul_mem_iff (show t ≠ 0 from ht0)).mp hdiff

#print axioms contraction

end AdditiveQueries
