import Mathlib.Data.Int.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace IntersectionDigits

/-- Ordinary addition of lifts differs from the binary lift by the product. -/
theorem bitCarry (x y : ℤ) (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) :
    x+y = (x+y)%2 + 2*(x*y) := by
  rcases hx with h | h <;> rcases hy with g | g <;> subst x <;> subst y <;> decide

/-- An odd pivot can be inverted using itself mod four. -/
theorem oddPivot (r : ℤ) : ((2*r+1)^2-1)%4 = 0 := by
  rw [show (2*r+1)^2-1=4*(r^2+r) by ring, Int.mul_emod_right]

/-- The three reductions of a triple in characteristic two agree. -/
theorem tripleTerm (x y z : ZMod 2) : x*(y*z)+y*(x*z)+z*(x*y)=x*y*z := by
  have h : (2 : ZMod 2) = 0 := by decide
  calc
    _ = x*y*z + 2*(x*y*z) := by ring
    _ = _ := by rw [h, zero_mul, add_zero]

/-- A common sign on a row cancels the signed cross term. -/
theorem sameSign (x y s : ZMod 2) : x*(s*y)+y*(s*x)=0 := by
  have h : (2 : ZMod 2) = 0 := by decide
  rw [show x*(s*y)+y*(s*x)=2*(x*y*s) by ring, h, zero_mul]

/-- Multiplying odd parity by a pair removes its two repeated indices. -/
theorem pairParity (x y t : ZMod 2) (h : x+y+t=1) : x*y = x*y*t := by
  fin_cases x <;> fin_cases y <;> fin_cases t <;> revert h <;> decide

#print axioms bitCarry
#print axioms oddPivot
#print axioms tripleTerm
#print axioms sameSign
#print axioms pairParity
end IntersectionDigits
