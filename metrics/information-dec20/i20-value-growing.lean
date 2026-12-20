import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace ValueGrowing
open Finset

/-- Each rounded bin is processed by the same law r on every source
row. The state-specific reveal may use a different residual law.
The conclusion includes zero source cells and zero residual mass. -/
theorem restore {U C : Type} [Fintype U] [Fintype C]
    (p : U → ℝ) (b : C → ℝ) (r : C → U → ℝ)
    (hp : ∀ u, 0 ≤ p u) (ps : ∑ u, p u = 1)
    (rs : ∀ c, ∑ u, r c u = 1)
    (cap : ∀ u, ∑ c, b c * r c u ≤ p u) :
    0 ≤ 1 - ∑ c, b c ∧
      ∃ q : U → ℝ, (∀ u, 0 ≤ q u) ∧ ∑ u, q u = 1 ∧
        ∀ u, (∑ c, b c * r c u) + (1 - ∑ c, b c) * q u = p u := by
  classical
  let a (u : U) := p u - ∑ c, b c * r c u
  have ha (u : U) : 0 ≤ a u := sub_nonneg.mpr (cap u)
  have sa : ∑ u, a u = 1 - ∑ c, b c := by
    unfold a
    rw [sum_sub_distrib, ps, sum_comm (s := univ) (t := univ)
      (f := fun u c => b c * r c u)]
    simp_rw [← mul_sum, rs, mul_one]
  have h : 0 ≤ 1 - ∑ c, b c := sa ▸ (sum_nonneg (fun u _ => ha u) : 0 ≤ ∑ u, a u)
  refine ⟨h, ?_⟩
  rcases h.eq_or_lt with hz | hpos
  · refine ⟨p, hp, ps, fun u => ?_⟩
    have le := single_le_sum (f := a) (fun w _ => ha w) (mem_univ u)
    rw [sa] at le
    unfold a at le
    rw [← hz, zero_mul, add_zero]
    linarith only [hz, le, cap u]
  · refine ⟨fun u => a u / (1 - ∑ c, b c), fun u => div_nonneg (ha u) h, ?_, ?_⟩
    · simp_rw [div_eq_mul_inv]
      rw [← sum_mul, sa, mul_inv_cancel₀ hpos.ne']
    · intro u
      rw [mul_div_cancel₀ _ hpos.ne']
      exact add_sub_cancel _ _

#print axioms restore
end ValueGrowing
