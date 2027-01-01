import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.FreeModule.Finite.Matrix
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Pi

/-!
A bound on unwanted alignments when the projecting map may depend on all
the weights. The vectors are linear equations on the common parameters.
An evaluation of those equations at one parameter is a linear functional.
-/

open Module Submodule

namespace PrunedRank

variable {I X V : Type} [Fintype I] [AddCommGroup V] [Module ℝ V]

/-- Once all the other occurrence weights are fixed, the equation for
each selected group depends affinely on its own remaining weight. -/
noncomputable def row (B L : I → V) (w : X → ℝ) (x : I → X) (i : I) : V :=
  B i + w (x i) • L i

/-- The evaluation may depend on the whole tuple, including the coordinates
where it must be nonzero on the coefficients of the remaining weights. -/
def hit (B L : I → V) (w : X → ℝ) (x : I → X) : Prop :=
  ∃ a : V →ₗ[ℝ] ℝ, (∀ i, a (row B L w x i) = 0) ∧ ∀ i, a (L i) ≠ 0

variable [Module.Finite ℝ V]

/-- A single coordinate of a bad tuple is forced by the others among
all bad tuples. Changing the parameter when changing that weight is allowed. -/
theorem forced (B L : I → V) (w : X → ℝ) (hw : Function.Injective w)
    (large : finrank ℝ V < Fintype.card I) (x : I → X) :
    ∃ i, ∀ y, hit B L w y → (∀ j, j ≠ i → y j = x j) → y = x := by
  classical
  have dep : ¬LinearIndependent ℝ (row B L w x) :=
    fun li => (not_le.mpr large) li.fintype_card_le_finrank
  rw [linearIndependent_iff_not_mem_span] at dep
  obtain ⟨i, hi⟩ := not_forall.mp dep
  have mem := not_not.mp hi
  refine ⟨i, ?_⟩
  rintro y ⟨a, vanish, nonzero⟩ agree
  have le : span ℝ (row B L w x '' (Set.univ \ {i})) ≤ LinearMap.ker a := by
    apply Submodule.span_le.mpr
    rintro _ ⟨j, hj, rfl⟩
    have hji : j ≠ i := hj.2
    change a (row B L w x j) = 0
    simpa only [row, agree j hji] using vanish j
  have hx := LinearMap.mem_ker.mp (le mem)
  have hy := vanish i
  simp only [row, map_add, map_smul, smul_eq_mul] at hx hy
  funext j
  by_cases h : j = i
  · subst j
    apply hw
    apply mul_right_cancel₀ (nonzero i)
    exact add_left_cancel (hy.trans hx.symm)
  exact agree j h

variable [DecidableEq I]

/-- Recover a free symbol by replacing a forced coordinate and recording
its position. The resulting product inequality also handles an empty grid. -/
theorem forced_count [Fintype X] (s : Finset (I → X))
    (h : ∀ x ∈ s, ∃ i, ∀ y ∈ s, (∀ j, j ≠ i → y j = x j) → y = x) :
    s.card * Fintype.card X ≤ Fintype.card I * Fintype.card (I → X) := by
  classical
  choose p hp using fun x : ↥s => h x.val x.property
  let f : (↥s × X) → (I × (I → X)) :=
    fun z => (p z.1, Function.update z.1.val (p z.1) z.2)
  have inj : Function.Injective f := by
    rintro ⟨x,u⟩ ⟨y,v⟩ e
    have eqp : p x = p y := congrArg Prod.fst e
    have eqf : Function.update x.val (p x) u =
        Function.update y.val (p y) v := congrArg Prod.snd e
    rw [← eqp] at eqf
    have ey : y.val = x.val := by
      apply hp x y.val y.property
      intro j hj
      simpa only [Function.update_of_ne hj] using (congrFun eqf j).symm
    have eu : u = v := by simpa using congrFun eqf (p x)
    exact Prod.ext (Subtype.ext ey.symm) eu
  simpa using Fintype.card_le_of_injective f inj

/-- For any chosen set of hits, the fraction is at most the number
of equations divided by the size of one weight alphabet. -/
theorem alignment [Fintype X] (B L : I → V) (w : X → ℝ)
    (hw : Function.Injective w) (large : finrank ℝ V < Fintype.card I)
    (s : Finset (I → X)) (hs : ∀ x ∈ s, hit B L w x) :
    s.card * Fintype.card X ≤ Fintype.card I * Fintype.card (I → X) := by
  apply forced_count
  intro x _
  obtain ⟨i, hi⟩ := forced B L w hw large x
  exact ⟨i, fun y hy => hi y (hs y hy)⟩

/-- Number of parameters when equations are on maps from m to n coordinates. -/
theorem parameter_count (m n : ℕ) :
    finrank ℝ (((Fin m → ℝ) →ₗ[ℝ] (Fin n → ℝ)) →ₗ[ℝ] ℝ) = m * n := by
  rw [Module.finrank_linearMap_self, Module.finrank_linearMap]
  simp

#print axioms forced
#print axioms forced_count
#print axioms alignment
#print axioms parameter_count

end PrunedRank
