import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ProductCheck

/-- q need not be divisible by L. -/
theorem floorCost (L q : ℕ) (hp : 0 < L) (big : 2 * L ≤ q) :
    8*q^2 ≤ 4*L^2 * (8*(q/L)^2) := by
  have f := Nat.lt_mul_div_succ q hp
  rw [Nat.mul_add, Nat.mul_one] at f
  have b : q ≤ 2*(L*(q/L)) := by omega
  have square := Nat.pow_le_pow_left b 2
  nlinarith only [square]

/-- Price the union of all wires in the direct layout. The last hypothesis
    counts the port lifts of columns, turns, internal paths and links. -/
theorem wireCost (M V I q k R : ℕ)
    (vertices : V + 24*M = 32*M^3) (internal : I + 40*M = 48*M^3)
    (scale : k ≤ q)
    (used : R ≤ 17 * (2*(V+8*M+I)*q*k + (2*I+4*M)*k^2)) :
    R ≤ 4352*M^3*q*k := by
  have a : 2*(V+8*M+I) ≤ 160*M^3 := by omega
  have b : 2*I+4*M ≤ 96*M^3 := by omega
  have u := Nat.mul_le_mul_right k (Nat.mul_le_mul_right q a)
  have w := Nat.mul_le_mul b (show k^2 ≤ q*k by rw [sq]; exact Nat.mul_le_mul_right k scale)
  nlinarith only [u,w,used]

/-- Work directly with the actual lifted degree. The bound on b is the
    contrapositive of the external connected-source theorem at this degree.
    The physical node count includes terminals. -/
theorem strictExponent (k b s : ℕ) (hs : 0 < s)
    (middle : 8*k^2 < 384*b)
    (degree : b ≤ 3*(256*Nat.clog 2 (2*s))) :
    (k:ℝ)^2 / 36864 - 2 < Real.logb 2 s := by
  let p := (Nat.clog 2 (2*s)).pred
  have bound : k^2 < 36864*(p+1) := by dsimp [p]; omega
  have realBound : (k:ℝ)^2 < 36864*((p:ℝ)+1) := by exact_mod_cast bound
  have step : 2^p < 2*s :=
    Nat.pow_pred_clog_lt_self (by decide) (by omega)
  have realStep : (2:ℝ)^p < 2*s := by exact_mod_cast step
  have logStep := Real.log_lt_log (by positivity) realStep
  have pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  rw [Real.log_pow, Real.log_mul (by norm_num) (by positivity)] at logStep
  rw [Real.logb]
  apply (lt_div_iff₀ pos).mpr
  linarith only [logStep, mul_lt_mul_of_pos_right realBound pos]

end ProductCheck

#print axioms ProductCheck.floorCost
#print axioms ProductCheck.wireCost
#print axioms ProductCheck.strictExponent
