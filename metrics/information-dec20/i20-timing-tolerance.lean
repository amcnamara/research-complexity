import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MajorityOverlap

/-- Under the common law of S and the first path, retain both
experiments independently given that path. -/
theorem intersect (p q : ℝ) (hp : p ≤ 1) (hq : q ≤ 1) :
    p+q-1 ≤ p*q := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hq)]

/-- The number of pinned bits is small if every added bit uses a
fixed amount of a common mutual information budget. -/
theorem pins (b : ℕ → ℝ) (k : ℕ) (t : ℝ)
    (step : ∀ i < k, t ≤ b i - b (i+1)) (last : 0 ≤ b k) :
    k*t ≤ b 0 := by
  have h : ∀ j ≤ k, (j:ℝ)*t ≤ b 0 - b j := by
    intro j
    induction j with
    | zero => intro _; simp
    | succ j ih =>
      intro h
      push_cast
      nlinarith [ih (Nat.le_of_succ_le h), step j h]
  linarith [h k le_rfl]

/-- The two orderings of membership entropy charge one common
reverse budget. The excess e includes both approximation errors. -/
theorem exposure (p r e x y block : ℝ)
    (low : 1-r-e ≤ block)
    (high : block ≤ (1-p)*(1-x)+p*(1-y)+e) :
    (1-p)*x+p*y ≤ r+2*e := by
  linarith

theorem reply (a g : ℝ) (ha : 0 ≤ a) (reg : 6*g ≤ 1+9*a) :
    2+(100000*a+101800*(1-a)+100000*(12/1000)*g)/2 ≤ 51002 ∧
    2+(100000*a+101800*(1-a))/2 ≤ 50902 := by
  constructor <;> linarith

/-- Forward information in the two tests forces different
false-positive ceilings on the same selected paths. -/
theorem force (x y : ℝ) (short : 50000*(1+x) ≤ 51004)
    (other : (100000/1000 + 101800*(999/1000) + (100000/3)*y)/2 ≤ 51004) :
    x < 202/10000 ∧ y < 64/10000 := by
  constructor <;> linarith

theorem barrier (x y : ℝ) (hx : 9284/10000 ≤ x) (hy : 972/1000 ≤ y) :
    9574/10000 < (1/3-1/1000)*x+(1-1/3+1/1000)*y := by
  linarith

#print axioms intersect
#print axioms pins
#print axioms exposure
#print axioms reply
#print axioms force
#print axioms barrier
end MajorityOverlap
