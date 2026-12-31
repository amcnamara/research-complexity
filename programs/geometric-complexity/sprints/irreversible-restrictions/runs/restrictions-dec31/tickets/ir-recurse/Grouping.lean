import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Module Finset
namespace GroupedLoss

variable {V U C J : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [AddCommGroup U] [Module ℝ U] [FiniteDimensional ℝ U] [Fintype J]

omit [FiniteDimensional ℝ U] in
theorem split (K : Submodule ℝ V) (f : V →ₗ[ℝ] U) :
    finrank ℝ (K.map f) + finrank ℝ ↥(K ⊓ LinearMap.ker f) = finrank ℝ K := by
  have q := LinearMap.finrank_range_add_finrank_ker (f.comp K.subtype)
  rw [LinearMap.range_comp, Submodule.range_subtype] at q
  have h := ((LinearMap.ker f).comap K.subtype).equivMapOfInjective
    K.subtype K.subtype_injective
  have hs := h.finrank_eq
  rw [Submodule.map_comap_eq, Submodule.range_subtype] at hs
  rw [← hs]
  exact q

/-- Pass an intersection bound for each coordinate to arbitrary
    coupled subspaces, charging each kernel dimension once. -/
theorem accumulate [DecidableEq C] (f : C → V →ₗ[ℝ] U)
    (W : C → J → Submodule ℝ U)
    (localBound : ∀ c (E : Submodule ℝ U),
      (∑ j, finrank ℝ ↥(E ⊓ W c j)) ≤ 4 * finrank ℝ E)
    (s : Finset C) (K : Submodule ℝ V)
    (sep : ∀ x ∈ K, (∀ c ∈ s, f c x = 0) → x = 0)
    (L : J → Submodule ℝ V) (sub : ∀ j, L j ≤ K)
    (entry : ∀ c ∈ s, ∀ j, (L j).map (f c) ≤ W c j) :
    (∑ j, finrank ℝ (L j)) ≤ 4 * finrank ℝ K := by
  induction s using Finset.induction_on generalizing K L with
  | empty =>
    have z : ∀ j, L j = ⊥ := by
      intro j
      exact eq_bot_iff.mpr fun x hx => sep x (sub j hx) (by simp)
    have eq : L = fun _ => ⊥ := funext z
    rw [eq]
    simp
  | @insert c s hc ih =>
    have under : (∑ j, finrank ℝ ↥(L j ⊓ LinearMap.ker (f c))) ≤
        4 * finrank ℝ ↥(K ⊓ LinearMap.ker (f c)) := by
      refine ih _ ?_ (fun j => L j ⊓ LinearMap.ker (f c))
        (fun j => inf_le_inf (sub j) le_rfl) ?_
      · intro x hx rest
        apply sep x hx.1
        intro i hi
        rcases mem_insert.mp hi with rfl | hi
        · exact hx.2
        · exact rest i hi
      · intro i hi j
        exact (Submodule.map_mono inf_le_left).trans
          (entry i (mem_insert_of_mem hi) j)
    have top : (∑ j, finrank ℝ ((L j).map (f c))) ≤
        4 * finrank ℝ (K.map (f c)) := by
      refine le_trans (sum_le_sum fun j _ => ?_) (localBound c (K.map (f c)))
      exact Submodule.finrank_mono
        (le_inf (Submodule.map_mono (sub j)) (entry c (mem_insert_self c s) j))
    simp_rw [← split (L _) (f c)]
    rw [sum_add_distrib, ← split K (f c)]
    omega

#print axioms split
#print axioms accumulate
end GroupedLoss
