import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace DigitCarry

/-- Quotient bit, including a negative product and a negative tail. -/
theorem half (a b r : ℤ) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) :
    ((1-2*a)*(1-2*b)+2*r)/2 = r - (a-b)^2 := by
  rcases ha with ha | ha <;> rcases hb with hb | hb <;> subst a <;> subst b <;>
    norm_num <;> omega

/-- Sign cuts do not affect the triangle parity. -/
theorem triangle (a b c : ℤ) :
    ((a-b)^2+(a-c)^2+(b-c)^2) % 2 = 0 := by
  have h : (a-b)^2+(a-c)^2+(b-c)^2 =
      2*(a^2+b^2+c^2-a*b-a*c-b*c) := by ring
  rw [h, Int.mul_emod_right]

/-- Three pair indicators have odd sum just for a majority of members. -/
theorem majority (a b c : ℤ) (ha : a = 0 ∨ a = 1)
    (hb : b = 0 ∨ b = 1) (hc : c = 0 ∨ c = 1) :
    (a*b+a*c+b*c)%2 = 1 ↔ 2 ≤ a+b+c := by
  rcases ha with h | h <;> rcases hb with g | g <;> rcases hc with k | k <;>
    subst a <;> subst b <;> subst c <;> decide

/-- The two ambiguous solutions differ on exactly one star of edges. -/
theorem deleteStar (p q : ℤ) (hp : p = 0 ∨ p = 1) (hq : q = 0 ∨ q = 1)
    (disjoint : p*q = 0) :
    (1-p)*(1-q) + (p-q)^2 = 1 := by
  rcases hp with h | h <;> rcases hq with g | g <;> subst p <;> subst q <;> norm_num at *

#print axioms half
#print axioms triangle
#print axioms majority
#print axioms deleteStar
end DigitCarry
