import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

namespace AdaptiveSelector

noncomputable def oddPart (a b : ℝ) : ℝ := (a - b) / 2
noncomputable def evenPart (a b c : ℝ) : ℝ := (a + b - 2*c) / 2

/-- Change of a three-point table after a unit signed step. -/
theorem step (a b c t : ℝ) (ht : t = 1 ∨ t = -1) :
    (if t = 1 then a else b) - c =
    oddPart a b * t + evenPart a b c := by
  rcases ht with rfl | rfl <;> norm_num [oddPart, evenPart] <;> ring

/-- The two summaries move by independently signed unit steps.
The shared model is held fixed during this change. -/
theorem edge (a b c p q r u v T : ℝ) (hu : u = 1 ∨ u = -1)
    (hv : v = 1 ∨ v = -1) :
    ((if u = 1 then a else b) + (if v = 1 then p else q)) - (c+r) =
    (oddPart a b * (T+u) + oddPart p q * v +
      (evenPart a b c + evenPart p q r) * v^2) - oddPart a b * T := by
  have hv2 : v^2 = 1 := by rcases hv with rfl | rfl <;> norm_num
  rw [hv2]
  linarith [step a b c u hu, step p q r v hv]

/-- Two equal count steps in one block restore the original parity. -/
theorem two_flips (a z T v : ℝ) (hv : v = 1 ∨ v = -1) :
    (a*T + z*(v+v)^2) - a*T = 4*z := by
  rcases hv with rfl | rfl <;> ring

#print axioms step
#print axioms edge
#print axioms two_flips
end AdaptiveSelector
