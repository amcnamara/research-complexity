import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ContactMoment

/-- A selected row survives when no rival is sampled. -/
theorem keep (p t m : ℝ) (hp : 0 ≤ p) (h : p*(2*t) = 1) (hm : m ≤ t) :
    1/2 ≤ 1 - m*p := by
  nlinarith only [h, mul_le_mul_of_nonneg_right hm hp]

theorem thinning (p t u v : ℝ) (hp : 0 ≤ p) (h : p*t = 1)
    (hv : p*u ≤ v) : u ≤ t*v := by
  have ht : 0 < t := by
    by_contra! hh
    nlinarith only [h, mul_nonpos_of_nonneg_of_nonpos hp hh]
  calc
    u = t*(p*u) := by rw [← mul_assoc, mul_comm t p, h, one_mul]
    _ ≤ t*v := mul_le_mul_of_nonneg_left hv ht.le

/-- The new slots preserve the equation at every measurement. -/
theorem switch (x a : ℝ) : a+(1-x)*(1-a)-x*a = 1-x := by ring

theorem probe (x a : ℝ) (hx : x = 0) (ha : a = 1) :
    (1-x)*(1-a) = 0 ∧ x*a = 0 ∧ a = 1 := by simp [hx, ha]

theorem reserve (c l m : ℝ) (hc : 0 ≤ c) (hl : 1 ≤ l) (hm : m ≤ c) :
    0 ≤ c*l-m := by
  nlinarith only [hm, mul_le_mul_of_nonneg_left hl hc]

theorem hide (j : ℕ) : j < 2^j := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [pow_succ]
    have ht : 0 < 2^j := by positivity
    omega

#print axioms keep
#print axioms thinning
#print axioms switch
#print axioms probe
#print axioms reserve
#print axioms hide
end ContactMoment
