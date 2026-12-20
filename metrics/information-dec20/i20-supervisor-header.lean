import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace OneBitMenu

noncomputable def mark (a g : ℝ) : ℝ :=
  (128 * (1-a) + 416*a + 415*(1-g) + 223*g) / 1024

theorem selector (a g : ℝ) :
    (6*g - 9*a ≤ 1 ∧ 513/1024 ≤ mark a g) ∨
    (15/16 ≤ 6*g - 9*a ∧ 513/1024 ≤ 1 - mark a g) ∨
    (15/16 ≤ 6*g - 9*a ∧ 6*g - 9*a ≤ 1) := by
  unfold mark
  rcases lt_or_ge (6*g - 9*a) (15/16) with h | h
  · left
    constructor <;> linarith
  rcases le_or_gt (6*g - 9*a) 1 with k | k
  · exact Or.inr (Or.inr ⟨h,k⟩)
  · right
    left
    constructor <;> linarith

theorem reply (a g : ℝ) (h : 6*g - 9*a ≤ 1) :
    2+(100000*a+101800*(1-a)+1200*g)/2 ≤ 51002 := by
  linarith

#print axioms selector
#print axioms reply
end OneBitMenu
