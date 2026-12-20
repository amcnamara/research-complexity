import Mathlib.Topology.Compactness.Compact
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith

namespace SignedCut

/-- Uniform cost by compactness, without any positive lower bound
on the integrated mass of a conditional table. -/
theorem compactFit {X G : Type*} [TopologicalSpace X] (s : Set X)
    (hs : IsCompact s) (err : G → X → ℝ) (cost : G → ℝ) (u : X → ℝ)
    (hc : ∀ g, Continuous (err g)) (hu : Continuous u)
    (τ : ℝ) (ht : 0 < τ) (hn : ∀ x ∈ s, 0 ≤ u x)
    (hfit : ∀ x ∈ s, ∃ g, err g x ≤ τ * (u x + 1)) :
    ∃ L : ℝ, ∀ x ∈ s, ∃ g, cost g ≤ L ∧ err g x < 2*τ*(u x+1) := by
  classical
  let U : G → Set X := fun g => {x | err g x < 2*τ*(u x+1)}
  have ho : ∀ g, IsOpen (U g) := fun g =>
    isOpen_lt (hc g) (continuous_const.mul (hu.add continuous_const))
  have cover : s ⊆ ⋃ g, U g := by
    intro x hx
    obtain ⟨g,hg⟩ := hfit x hx
    exact Set.mem_iUnion.mpr ⟨g, hg.trans_lt (by nlinarith [hn x hx])⟩
  obtain ⟨t, h⟩ := hs.elim_finite_subcover U ho cover
  refine ⟨∑ g ∈ t, |cost g|, ?_⟩
  intro x hx
  obtain ⟨g,hg⟩ := Set.mem_iUnion.mp (h hx)
  obtain ⟨htg, hu'⟩ := Set.mem_iUnion.mp hg
  refine ⟨g, (le_abs_self _).trans ?_, hu'⟩
  exact Finset.single_le_sum (f := fun j => |cost j|) (fun i _ => abs_nonneg _) htg

/-- A bad product estimate cannot cause excess mass after a squared selector. -/
theorem selector {G : Type*} (s : Finset G) (L : ℝ) (a p : G → ℝ)
    (ha : ∀ g ∈ s, a g ≤ L) :
    Real.exp (L + ∑ g ∈ s, (a g-L)*p g^2) ≤ Real.exp L := by
  apply Real.exp_le_exp.mpr
  exact add_le_of_nonpos_right (Finset.sum_nonpos fun g hg =>
    mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (ha g hg)) (sq_nonneg _))

#print axioms compactFit
#print axioms selector
end SignedCut
