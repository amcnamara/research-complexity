import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseRepair

noncomputable def choose2 (x : ℝ) := x*(x-1)/2

/-- Exclude the core pairs and pairs of outside labels on each side
    of the last mask. The latter two sets need not have equal size. -/
theorem cap (r t x y : ℝ) (hr : 32 ≤ r) (ht : 4*t ≤ r)
    (h : x+y = 2*r+1-t) :
    11*(choose2 (3*r)-choose2 (r-1)-choose2 x-choose2 y) ≤ 8*choose2 (3*r) := by
  have prod : 0 ≤ (x+y-1-7*r/4)*(x+y-1+7*r/4) :=
    mul_nonneg (by linarith) (by linarith)
  unfold choose2
  nlinarith [sq_nonneg (x-y), sq_nonneg (r-32)]

/-- The linear score loses exactly a square at the true frequency. -/
theorem margin (p q : ℝ) : p*p-(2*p*q-q*q)=(p-q)^2 := by ring

/-- One incorrect label in a pair pays for its entire moment error. -/
theorem correction (eta theta change : ℝ) (a : 0 ≤ eta) (b : 0 ≤ theta)
    (c : -1 ≤ change) (ok : change = 0 ∨ 1 ≤ eta ∨ 1 ≤ theta) :
    0 ≤ eta + theta + change := by
  rcases ok with h|h|h <;> linarith

/-- The unused pool choices all contribute the core word. -/
theorem missing (u t a : ℝ) (h : ℝ → ℝ) :
    a*((t-u)*h 0 + u*h 1) = a*t*h 0 + a*u*(h 1-h 0) := by ring

/-- On moving weights, the other endpoint choice is strictly worse. -/
theorem nearer (p e : ℝ) (he : 0 < e) :
    (p-e-p)^2 < (p-e-(p+e))^2 ∧ (p+2*e-(p+e))^2 < (p+2*e-p)^2 := by
  constructor <;> nlinarith [sq_pos_of_pos he]

#print axioms cap
#print axioms margin
#print axioms correction
#print axioms missing
#print axioms nearer
end DenseRepair
