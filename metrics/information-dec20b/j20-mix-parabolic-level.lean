import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ParabolicLevel

theorem unorderedPair {a b c d : ℤ}
    (h : a+b=c+d) (g : a^2+b^2=c^2+d^2) :
    (a=c ∧ b=d) ∨ (a=d ∧ b=c) := by
  have t : (a-c)*(a-d) = 0 := by
    have hb : b=c+d-a := by linarith
    rw [hb] at g
    nlinarith [g]
  rcases mul_eq_zero.mp t with w|w
  · left; constructor <;> linarith
  · right; constructor <;> linarith

theorem leadingDominates (p v d : ℤ) (hu : v < p) (hl : -p < v)
    (hd : d = 1 ∨ d = -1) : p*d+v ≠ 0 := by
  rcases hd with rfl|rfl <;> linarith

theorem lift (m pad logMass logV labels h div : ℝ)
    (lo : m+pad+logMass ≤ labels+pad+h)
    (hi : 2*h ≤ logV+2*div)
    (kl : div ≤ -logMass) :
    m+2*logMass-logV/2 ≤ labels := by linarith

#print axioms unorderedPair
#print axioms leadingDominates
#print axioms lift
end ParabolicLevel
