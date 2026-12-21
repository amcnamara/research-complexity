import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace ProfileDeployment

-- Conditional rejection error, weighted by the same acceptance mass
-- that occurs in the address marginal.
theorem paidTail (a : ℝ) (hb : a ≤ 1) (L : ℕ) :
    ((L : ℝ)+1)*a*(1-a)^L + (1-a)^(L+1) ≤ 1 := by
  have h : 0 ≤ 1-a := sub_nonneg.mpr hb
  induction L with
  | zero => simp
  | succ k ih =>
    push_cast
    have hn : 0 ≤ (k:ℝ) := Nat.cast_nonneg k
    have z := mul_nonneg (mul_nonneg (add_nonneg hn zero_le_one)
        (sq_nonneg a)) (pow_nonneg h k)
    rw [pow_succ (1-a) (k+1), pow_succ (1-a) k]
    rw [pow_succ] at ih
    nlinarith only [ih,z]

-- Averaging label-weighted independent draws reproduces the joint law.
theorem posteriorProduct (x y X Y p : ℝ) (hx : 0 < X) (hy : 0 < Y) :
    (p*X*Y)*(x/X)*(y/Y) = p*x*y := by
  field_simp
  ring

-- An exponential moment at each of the two translated centers
-- controls the second moment without a dimension factor.
theorem directional (u : ℝ) : u^2 ≤ Real.exp u + Real.exp (-u) := by
  have side (x : ℝ) (hx : 0 ≤ x) : x^2 ≤ Real.exp x := by
    have h := Real.add_one_le_exp (x/2-1)
    have w := Real.add_one_le_exp 1
    have t : x ≤ Real.exp (x/2) := by
      calc
        x = (1+1) * (x/2-1+1) := by ring
        _ ≤ Real.exp 1 * Real.exp (x/2-1) :=
          mul_le_mul w h (by linarith) (Real.exp_pos _).le
        _ = _ := by rw [← Real.exp_add]; congr 1; ring
    calc
      x^2 ≤ Real.exp (x/2)^2 := by nlinarith
      _ = _ := by rw [sq, ← Real.exp_add, add_halves]
  rcases le_total 0 u with h|h
  · linarith [side u h, Real.exp_pos (-u)]
  · nlinarith [side (-u) (by linarith), Real.exp_pos u]

#print axioms paidTail
#print axioms posteriorProduct
#print axioms directional
end ProfileDeployment
