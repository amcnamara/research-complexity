import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Module Finset
namespace StrictSplit

variable {V J : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [Fintype J] [DecidableEq J]

/-- A two-query split cannot raise twice the rank less the
    sum of the individual supported ranks. No independence of the
    subspaces P is needed for this local inequality. -/
theorem two (W : Submodule ℝ V) (P : J → Submodule ℝ V)
    (x y : V) (a b : J) (distinct : a ≠ b)
    (hx : x ∈ P a) (hy : y ∈ P b) (old : x + y ∈ W) :
    let U := W ⊔ Submodule.span ℝ {x}
    2 * finrank ℝ U + (∑ j, finrank ℝ ↥(W ⊓ P j)) ≤
      2 * finrank ℝ W + ∑ j, finrank ℝ ↥(U ⊓ P j) := by
  intro U
  have inc : W ≤ U := le_sup_left
  by_cases h : x ∈ W
  · have h' : U = W := sup_eq_left.mpr ((Submodule.span_singleton_le_iff_mem x W).mpr h)
    rw [h']
  have xU : x ∈ U := (le_sup_right : Submodule.span ℝ {x} ≤ U)
    (Submodule.subset_span (Set.mem_singleton _))
  have yU : y ∈ U := by simpa using U.sub_mem (inc old) xU
  have hn : y ∉ W := fun hy' => h (by simpa using W.sub_mem old hy')
  have one (j : J) (z : V) (hz : z ∈ P j) (hzU : z ∈ U) (hzW : z ∉ W) :
      finrank ℝ ↥(W ⊓ P j) < finrank ℝ ↥(U ⊓ P j) := by
    apply Submodule.finrank_lt_finrank_of_lt
    exact ⟨inf_le_inf inc le_rfl,
      fun back => hzW (back (show z ∈ U ⊓ P j from ⟨hzU, hz⟩)).1⟩
  have gain (j : J) :
      finrank ℝ ↥(W ⊓ P j) + ((if j = a then 1 else 0) + (if j = b then 1 else 0))
        ≤ finrank ℝ ↥(U ⊓ P j) := by
    by_cases ha : j = a
    · subst j
      simpa [distinct] using Nat.succ_le_of_lt (one a x hx xU h)
    by_cases hb : j = b
    · subst j
      simpa [ha] using Nat.succ_le_of_lt (one b y hy yU hn)
    simp only [if_neg ha, if_neg hb, add_zero]
    exact Submodule.finrank_mono (inf_le_inf inc le_rfl)
  have total := sum_le_sum (s := univ) fun j _ => gain j
  simp [sum_add_distrib] at total
  have nx : x ≠ 0 := by
    intro z
    exact h (z.symm ▸ W.zero_mem)
  have r := W.finrank_sup_add_finrank_inf_eq (Submodule.span ℝ {x})
  rw [finrank_span_singleton nx] at r
  change finrank ℝ U + _ = _ at r
  omega

#print axioms two
end StrictSplit
