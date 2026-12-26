import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Packed

/-- Keeping any mixture of bits of a summand and of its sum with a
    fixed integer still determines the summand, including carries. -/
theorem digitMix (x y c : ℕ)
    (h : ∀ i, x.testBit i = y.testBit i ∨ (x+c).testBit i = (y+c).testBit i) :
    x = y := by
  apply Nat.eq_of_testBit_eq
  intro i
  induction i generalizing x y c with
  | zero =>
    have h0 := h 0
    simp only [Nat.testBit_zero, decide_eq_decide] at h0 ⊢
    omega
  | succ i ih =>
    have h0 := h 0
    simp only [Nat.testBit_zero, decide_eq_decide] at h0
    have p : x % 2 = y % 2 := by omega
    rw [Nat.testBit_add_one, Nat.testBit_add_one]
    apply ih (x/2) (y/2) ((x%2+c)/2)
    intro j
    have hx : x/2 + (x%2+c)/2 = (x+c)/2 := by omega
    have hy : y/2 + (x%2+c)/2 = (y+c)/2 := by omega
    rw [hx, hy, Nat.testBit_div_two, Nat.testBit_div_two,
        Nat.testBit_div_two, Nat.testBit_div_two]
    exact h (j+1)

/-- The linear and quadratic coordinates propagated at every vertex. -/
theorem moments (t b l r : ℝ) :
    t*(b*l + b*r) = (t*b)*(l+r) ∧
    t^2*((b*l)^2+(b*r)^2+2*(b*l)*(b*r)) = ((t*b)*(l+r))^2 := by
  constructor <;> ring

/-- A squared sum of three signed normalized readings is bounded by
    a complementary list of three squared differences. -/
theorem three (x y z : ℝ) :
    (x-y)^2+(x-z)^2+(y-z)^2 = 3*(x^2+y^2+z^2)-(x+y+z)^2 := by ring

#print axioms digitMix
#print axioms moments
#print axioms three
end Packed
