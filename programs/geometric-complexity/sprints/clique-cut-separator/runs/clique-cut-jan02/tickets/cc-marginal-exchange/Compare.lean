import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ExchangeComparison

/-- Evaluation at each bank parameter singles out one minor. -/
theorem separated {ι V : Type*} [Fintype ι] [AddCommGroup V] [Module ℝ V]
    [Module.Finite ℝ V] (p : ι → V) (eval : ι → V →ₗ[ℝ] ℝ)
    (own : ∀ i, eval i (p i) ≠ 0)
    (other : ∀ i j, j ≠ i → eval i (p j) = 0) :
    Fintype.card ι ≤ Module.finrank ℝ V := by
  classical
  have hi : LinearIndependent ℝ p := by
    rw [Fintype.linearIndependent_iff]
    intro c h i
    have he := congrArg (eval i) h
    rw [map_sum, Finset.sum_eq_single i, map_smul, smul_eq_mul, map_zero] at he
    · exact (mul_eq_zero.mp he).resolve_right (own i)
    · intro j _ hji
      rw [map_smul, other i j hji, smul_zero]
    · simp
  exact hi.fintype_card_le_finrank

/-- On another set, even the entire error rank cannot fill the gap. -/
theorem miss (n u w z : ℕ) (hr : z ≤ u+w) (hd : u+2*w < n) :
    z < n-w := by omega

/-- The inserted diagonal beyond xxᵀ is different at every label. -/
theorem distinct (x y t r : ℝ) (hne : x ≠ y) (hsize : r*(x+y) < t) :
    x*(t-r*x) ≠ y*(t-r*y) := by
  intro h
  have e : (x-y)*(t-r*(x+y)) = 0 := by linarith
  exact (mul_ne_zero (sub_ne_zero.mpr hne) (sub_pos.mpr hsize).ne') e

/-- The additional exchangeable component has a nonzero diagonal contrast. -/
theorem contrast (r : ℝ) :
    6*(2*r-1)-6*(r-2) = 6*(r+1) := by ring

#print axioms separated
#print axioms miss
#print axioms distinct
#print axioms contrast

end ExchangeComparison
