import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace IntegralSection

/-- For a two-bit table, z is the mass at 11 and a,b are its singleton means.
    D = 1 - Pr[unequal] controls both signs of a + b - 1. -/
theorem reader (a b z : ℝ) (h11 : 0 ≤ z) (h00 : 0 ≤ 1-a-b+z) :
    a+b-1 ≤ 1-(a+b-2*z) ∧ 1-a-b ≤ 1-(a+b-2*z) := by
  constructor <;> linarith

/-- Three reader errors and a budget for each endpoint path suffice.
    E counts all reader errors, g the primary loss. -/
theorem odd (x y z e f h E g : ℝ)
    (hxy : x+y-1 ≤ e+2*g) (hxz : x+z-1 ≤ f+2*g)
    (hyz : 1-y-z ≤ h+2*g) (sub : e+f+h ≤ E) :
    2*x-1 ≤ E+6*g := by
  linarith

/-- The bonus cannot pay for a primary loss or a reader error.
    The objective is written after subtracting the two fixed constants. -/
theorem price (x E g M : ℝ) (ep : 0 ≤ E) (gp : 0 ≤ g) (large : 3 < M)
    (bound : 2*x-1 ≤ E+6*g) :
    x-E-M*g ≤ 1/2 ∧ (1/2 ≤ x-E-M*g → E=0 ∧ g=0 ∧ x=1/2) := by
  have cover := mul_le_mul_of_nonneg_right large.le gp
  constructor
  · linarith
  intro win
  have zero : g = 0 := by
    by_contra h
    have strict := mul_lt_mul_of_pos_right large (lt_of_le_of_ne gp (Ne.symm h))
    linarith
  subst g
  simp only [mul_zero] at win
  exact ⟨by linarith, rfl, by linarith⟩

theorem halves (x y z : ℝ) (xy : x+y=1) (xz : x+z=1) (yz : y+z=1) :
    x=1/2 ∧ y=1/2 ∧ z=1/2 := by
  exact ⟨by linarith, by linarith, by linarith⟩

#print axioms reader
#print axioms odd
#print axioms price
#print axioms halves
end IntegralSection
