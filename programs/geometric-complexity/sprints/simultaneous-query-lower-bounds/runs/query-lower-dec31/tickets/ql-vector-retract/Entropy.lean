import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ActiveTags

/-- On the active coefficient space both the actual substitutions
    and the linear proxy cancel the recorded zero equations. -/
theorem agreement {F C E : Type*} [Field F] [AddCommGroup C] [Module F C]
    [AddCommGroup E] [Module F E] (actual proxy : C →ₗ[F] E)
    (J : Set C) (offset : C → E)
    (ha : ∀ j ∈ J, offset j + actual j = 0)
    (hp : ∀ j ∈ J, offset j + proxy j = 0)
    {c : C} (hc : c ∈ Submodule.span F J) : actual c = proxy c := by
  have sub : Submodule.span F J ≤ LinearMap.ker (actual - proxy) := by
    refine Submodule.span_le.mpr ?_
    intro j hj
    change j ∈ LinearMap.ker (actual - proxy)
    rw [LinearMap.mem_ker, LinearMap.sub_apply, sub_eq_zero]
    exact add_left_cancel ((ha j hj).trans (hp j hj).symm)
  simpa [LinearMap.mem_ker, sub_eq_zero] using sub hc

/-- The upper bound uses a half bit per split. The lower bound uses
    dimension loss only in the more probable child. -/
theorem codimension (entropy final expectedVisits expectedLoss : ℝ)
    (h₁ : final ≤ entropy + expectedVisits / 2)
    (h₂ : expectedLoss ≤ final)
    (h₃ : 15 * expectedVisits ≤ 16 * expectedLoss) :
    7 * expectedLoss ≤ 15 * entropy := by
  linarith

theorem bound (B L : ℝ) (hb : 0 < B) (h : B ≤ 17 + 3 * (L / B)) :
    B * B ≤ 17 * B + 3 * L := by
  have eq := (le_div_iff₀ hb).mp (show B - 17 ≤ (3 * L) / B by
    rw [mul_div_assoc]
    linarith)
  linarith

#print axioms agreement
#print axioms codimension
#print axioms bound

end ActiveTags
