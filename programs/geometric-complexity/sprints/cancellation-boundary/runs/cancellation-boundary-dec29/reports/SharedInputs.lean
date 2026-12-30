import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.Data.Finset.Lattice.Fold

/- A prefix has only finitely many possible slope matrices, even if the
   intercepts depend on the size of the box. The required probe radius may
   depend on the slope matrix, and the attaining box may be larger. -/
namespace SharedInputs

theorem chooseRadius {ι : Type*} [Fintype ι] (need : ι → ℕ)
    (valid : ι → ℕ → Prop) (allBoxes : ∀ r, ∃ i, valid i r) :
    ∃ i r, need i ≤ r ∧ valid i r := by
  obtain ⟨i, hi⟩ := allBoxes (Finset.univ.sup need)
  exact ⟨i, _, Finset.le_sup (f := need) (Finset.mem_univ i), hi⟩

variable {K V E : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup E] [Module K E]

/-- Extend the coordinate selector on the transverse face while annihilating
    every observed direction. No assumption about inner products or bases. -/
theorem extendSelector (U W : Submodule K V) (sep : Disjoint U W)
    (read : U →ₗ[K] E) :
    ∃ A : V →ₗ[K] E, (∀ u : U, A u = read u) ∧ (∀ w ∈ W, A w = 0) := by
  let f := W.mkQ.comp U.subtype
  have hk : LinearMap.ker f = ⊥ := by
    rw [eq_bot_iff]
    intro x hx
    have hw : (x : V) ∈ W := by
      change W.mkQ x = 0 at hx
      exact (Submodule.Quotient.mk_eq_zero W).mp hx
    have hx0 : x = 0 := Subtype.ext (Submodule.disjoint_def.mp sep x x.property hw)
    rw [hx0]
    exact (⊥ : Submodule K U).zero_mem
  obtain ⟨g, hg⟩ := f.exists_leftInverse_of_injective hk
  refine ⟨read.comp (g.comp W.mkQ), ?_, ?_⟩
  · intro u
    change read ((g.comp f) u) = read u
    rw [hg]
    rfl
  · intro w hw
    have hz : W.mkQ w = 0 := (Submodule.Quotient.mk_eq_zero W).mpr hw
    simp only [LinearMap.comp_apply, hz, map_zero]

/-- Testing any terminal linear functional on the chosen image leaves the
    entire vector of linear observations unchanged. -/
theorem commonValue {ι : Type*} (A : V →ₗ[K] E) (obs : ι → V)
    (killed : ∀ i, A (obs i) = 0) (base : V →ₗ[K] K) (v : E →ₗ[K] K) :
    ∀ i, (base + v.comp A) (obs i) = base (obs i) := by
  intro i
  simp [killed]

#print axioms chooseRadius
#print axioms extendSelector
#print axioms commonValue
end SharedInputs
