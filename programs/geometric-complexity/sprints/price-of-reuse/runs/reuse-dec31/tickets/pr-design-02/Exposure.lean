import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Coefficient uniqueness needs both an inactive basis and the free-equation kernel. -/
namespace SiblingExposure

variable {E F T : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup F]
    [Module ℝ F] [AddCommGroup T] [Module ℝ T]

/-- A short feasible move in a fiber detects a multiplier on its direction. -/
theorem suppress (g : E →ₗ[ℝ] ℝ) (y v : E) (e : ℝ) (he : 0 < e)
    (same : g (y + e • v) = g y) : g v = 0 := by
  rw [map_add, map_smul, smul_eq_mul] at same
  exact (mul_eq_zero.mp (by linarith : e * g v = 0)).resolve_left he.ne'

/-- On the common-price space, the inactive columns span the kernel of
evaluation at the selected child. The base columns then fix all coefficients. -/
theorem identify (U : E →ₗ[ℝ] F) (ev : F →ₗ[ℝ] T)
    (base : T →ₗ[ℝ] E) (g : E →ₗ[ℝ] ℝ) (trueWeight : T →ₗ[ℝ] ℝ)
    (sectionAt : ∀ u, ev (U (base u)) = u)
    (onBase : ∀ u, g (base u) = trueWeight u)
    (ann : ∀ v, U v = 0 → g v = 0)
    (inactive : ∀ f, ev f = 0 → ∃ y, U y = f ∧ g y = 0) (z : E) :
    g z = trueWeight (ev (U z)) := by
  let w := z - base (ev (U z))
  have hz : ev (U w) = 0 := by simp [w, map_sub, sectionAt]
  obtain ⟨y, hy, hg⟩ := inactive (U w) hz
  have h := ann (w - y) (by rw [map_sub, hy, sub_self])
  rw [map_sub, hg, sub_zero] at h
  change g (z - base (ev (U z))) = 0 at h
  simpa only [map_sub, onBase, sub_eq_zero] using h

theorem pair (a b v w : ℝ) :
    (a-v)*(b-w) = a*b - w*a - v*b + v*w := by ring

theorem reserve (a v : ℝ) (ha : a = 0 ∨ a = 1) (hv : v = 0 ∨ v = 1) :
    (2*v-1)*(1/2-a) + 1/2 = if a = v then 0 else 1 := by
  rcases ha with rfl|rfl <;> rcases hv with rfl|rfl <;> norm_num

#print axioms suppress
#print axioms identify
#print axioms pair
#print axioms reserve
end SiblingExposure
