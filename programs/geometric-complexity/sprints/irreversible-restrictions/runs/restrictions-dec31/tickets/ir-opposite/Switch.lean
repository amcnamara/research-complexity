import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic

/-! A triangular change of comparison choices can introduce only the span
of the earlier rows it changes. The two resolutions need not be feasible.
The first vector space contains gap rows, not gate values. -/
namespace Opposite

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Both recurrences are indexed by physical gates. The coefficients s and t
may be arbitrary real multipliers. In the application they are bits. -/
theorem change (b d e : ℕ → V) (a : ℕ → ℕ → ℝ) (s t : ℕ → ℝ)
    (hd : ∀ i, d i = b i + ∑ j ∈ Finset.range i, a i j • (s j • d j))
    (he : ∀ i, e i = b i + ∑ j ∈ Finset.range i, a i j • (t j • e j))
    (W : Submodule ℝ V) (i : ℕ) (diff : ∀ j < i, t j ≠ s j → d j ∈ W) :
    e i - d i ∈ W := by
  induction i using Nat.strong_induction_on with
  | h i ih =>
    rw [hd i, he i, add_sub_add_left_eq_sub, ← Finset.sum_sub_distrib]
    refine Submodule.sum_mem W fun j hj => ?_
    have hji := Finset.mem_range.mp hj
    have change_j := ih j hji (fun k hk => diff k (lt_trans hk hji))
    rw [← smul_sub]
    apply W.smul_mem
    by_cases heq : t j = s j
    · rw [heq, ← smul_sub]
      exact W.smul_mem _ change_j
    · have dm := diff j hji heq
      have em : e j ∈ W := by simpa using W.add_mem change_j dm
      exact W.sub_mem (W.smul_mem _ em) (W.smul_mem _ dm)

/-- A switch at a real facet costs only one additional reference row.
c scales the changed gap back to the actual facet normal. -/
theorem wall (W : Submodule ℝ V) (u d e : V) (c : ℝ)
    (row : e - d ∈ W) (atWall : u = c • e) :
    u - c • d ∈ W := by
  rw [atWall, ← smul_sub]
  exact W.smul_mem _ row

end Opposite

#print axioms Opposite.change
#print axioms Opposite.wall
