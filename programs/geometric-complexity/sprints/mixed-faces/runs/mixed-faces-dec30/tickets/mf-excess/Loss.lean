import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrdinaryLoss

theorem binomial (j : ℕ) :
    2*j+2 ≤ 2*2^j ∧ j*j+j+2 ≤ 2*2^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ]
    constructor <;> nlinarith [ih.1, ih.2]

theorem below (u v h : ℕ) (s : u+v < 2*h) :
    u*v + h ≤ h*h := by
  have sq : 4*(u*v) ≤ (u+v)^2 := by
    nlinarith [sq_nonneg ((u:ℤ) - v)]
  have hc : (u+v)^2+4*h ≤ 4*h*h+1 := by
    nlinarith [Nat.mul_le_mul (show u+v ≤ 2*h-1 by omega)
      (show u+v ≤ 2*h-1 by omega), Nat.sub_add_cancel (show 1 ≤ 2*h by omega)]
  nlinarith

theorem above (u v h j : ℕ) (pos : 1 ≤ h) (s : u+v = 2*h+j) :
    u*v + h ≤ h*h+h*2^j := by
  have squares : 4*(u*v) ≤ (2*h+j)^2 := by
    rw [← s]
    nlinarith [sq_nonneg ((u:ℤ) - v)]
  by_cases hj : j = 1
  · subst j
    nlinarith
  have large : 2*j ≤ j*j := by
    by_cases hz : j = 0
    · simp [hz]
    · have : 2 ≤ j := by omega
      exact Nat.mul_le_mul_right j this
  have b := (binomial j).2
  have key : j*j+4*j+4 ≤ 4*2^j := by linarith
  nlinarith [Nat.mul_le_mul_left h key, Nat.mul_le_mul_right (j*j) pos]

theorem finalCount (p d r k lost b : ℝ) (hk : 1 < k) (hd : d = (r*k)^2)
    (small : b ≤ p*r^2)
    (full : p*d ≤ k*(k-1)*lost+k*b) : p*r^2 ≤ lost := by
  rw [hd] at full
  have hpos : 0 < k := by linarith
  apply le_of_mul_le_mul_left _ (mul_pos hpos (sub_pos.mpr hk))
  linarith [mul_le_mul_of_nonneg_left small hpos.le]

theorem cycle (a b c d : Bool) :
    ! (((a ^^ b) ^^ (a ^^ d)) ^^ ((c ^^ b) ^^ (c ^^ d))) = true := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

#print axioms binomial
#print axioms below
#print axioms above
#print axioms finalCount
#print axioms cycle
end OrdinaryLoss
