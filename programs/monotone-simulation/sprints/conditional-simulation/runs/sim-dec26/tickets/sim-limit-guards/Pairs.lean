import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local facts for the two-edge correction in pairs.md. -/

namespace LimitGuards

def bit (x : Bool) : ℕ := if x then 1 else 0

/-- A and B are the low and high continuations of the NOT wire. -/
theorem positiveCuts (A B g : Bool) (h : A = true → B = true) :
    bit (if g then A else B) + bit g =
    bit (B || g) + bit (A && g) := by
  cases A <;> cases B <;> cases g <;> simp_all [bit]

theorem pairSum (e f : Bool) :
    bit (e && f) + bit (e || f) = bit e + bit f := by
  cases e <;> cases f <;> decide

/-- j and l are the adjacent and disjoint densities. -/
def load (p j l : ℝ) := p*j + (1-p)*l

theorem moreAdjacent (p r a j l x : ℝ) (h : p-r = a*(1-r)) :
    load p j l + a*(2*x-j) = (1-a)*load r j l + 2*a*x := by
  unfold load
  rw [show p = r + a*(1-r) by linarith]
  ring

theorem lessAdjacent (p r a j l : ℝ) (h : r-p = a*(1-r)) :
    load p j l + a*j = (1+a)*load r j l := by
  unfold load
  rw [show p = r - a*(1-r) by linarith]
  ring

/-- Endpoint equality of the chosen helper certifies minimax oscillation. -/
theorem optimal {X : Type} [Preorder X] (g helper alt : X → ℝ)
    (l h : X) (hlh : l ≤ h) (hmono : Monotone alt)
    (constant : helper l = helper h)
    (lo hi : ℝ) (hl : lo = g l + helper l) (hh : hi = g h + helper h) :
    hi - lo ≤ (g h + alt h) - (g l + alt l) := by
  linarith [hmono hlh]

#print axioms positiveCuts
#print axioms pairSum
#print axioms moreAdjacent
#print axioms lessAdjacent
#print axioms optimal

end LimitGuards
