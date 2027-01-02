import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MomentTree

/-- Prefix along one tree edge when the last sign is appended. -/
theorem appendSign (x y p q : ℝ) :
    y*q-x*p = p*(y-x) + y*(q-p) := by ring

/-- Split the difference of products into changes with the
bounded prefix on opposite sides. -/
theorem productChange (a b c d : ℝ) :
    b*d-a*c = (b-a)*d + a*(d-c) := by ring

/-- A row with the reproduced prefix moments has zero signed mass
against the prefix restricted to a directed disagreement. -/
theorem noMass (p q b : ℝ) (hb : b^2 = 1) (hq : q = b*p) :
    (p-b*q)/2 = 0 := by
  rw [hq, ← mul_assoc, ← pow_two, hb]
  ring

/-- A bounded signed row correction consumes part of the
constant disagreement price in two nonnegative products. -/
theorem splitSign (a s t : ℝ) (ha : -t ≤ a) (hb : a ≤ t)
    (hs : s^2 = 1) :
    0 ≤ t+a ∧ 0 ≤ t-a ∧ 0 ≤ (1+s)/2 ∧ 0 ≤ (1-s)/2 ∧
    (t+a)*((1+s)/2)+(t-a)*((1-s)/2) = t+a*s := by
  refine ⟨by linarith, by linarith, ?_, ?_, by ring⟩
  · nlinarith [sq_nonneg (s+1)]
  · nlinarith [sq_nonneg (s-1)]

/-- A strict threshold gives two nonnegative leftover terms. -/
theorem leftovers (x y l u : ℝ) (hx : x ≤ l) (hy : u ≤ y) (hg : l < u) :
    0 < u-l ∧ 0 ≤ l-x ∧ 0 ≤ y-u ∧ y-x = (u-l)+(l-x)+(y-u) := by
  exact ⟨by linarith, by linarith, by linarith, by ring⟩

#print axioms appendSign
#print axioms productChange
#print axioms noMass
#print axioms splitSign
#print axioms leftovers
end MomentTree
