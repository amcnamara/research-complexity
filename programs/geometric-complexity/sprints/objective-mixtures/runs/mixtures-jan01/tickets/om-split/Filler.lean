import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace SplitFiller
noncomputable section

def g (x : ℝ) := (x-1)*(x-2)/2
def pairs (x : ℝ) := x*(x-1)/2

/-- The selector and at most one filler hit, with arbitrary remaining hits. -/
theorem small (w x j : ℝ) (hw : w = 0 ∨ w = 1) (hx : x = 0 ∨ x = 1) :
    g (w+x+j) = (1-w)*(1-x)*(1-j) + w*x*j + pairs j := by
  unfold g pairs
  rcases hw with rfl | rfl <;> rcases hx with rfl | rfl <;> ring

theorem large (w j : ℝ) :
    g (w+j) = g w + (w-1)*j + pairs j := by
  unfold g pairs
  ring

theorem coefficient (q t : ℝ) (hq : 2 ≤ q) (ht : 1/2 ≤ t) :
    q*t-1 = (q-2)*t + (2*t-1) ∧ 0 ≤ (q-2)*t ∧ 0 ≤ 2*t-1 := by
  exact ⟨by ring, mul_nonneg (by linarith) (by linarith), by linarith⟩

theorem missing (r l : ℝ) :
    (1+l)/r * (1-l) = (1-l^2)/r := by ring

/-- A neutral split is positive on both sides when the marker is absent
    and the change is strictly between -1 and 1. -/
theorem splitCost (p z c : ℝ) (hp : p = 0 ∨ p = 1)
    (hz : -1 < z ∧ z < 1) (root : p = 1 → z = 0) :
    0 ≤ 1-p+z ∧ 0 ≤ 1-p-z ∧
      c/2*(1-p+z) + c/2*(1-p-z) = c*(1-p) := by
  rcases hp with rfl | rfl
  · exact ⟨by linarith, by linarith, by ring⟩
  · rw [root rfl]
    exact ⟨by linarith, by linarith, by ring⟩

#print axioms small
#print axioms large
#print axioms coefficient
#print axioms missing
#print axioms splitCost
end
end SplitFiller
