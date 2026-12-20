import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace BornCompile

-- (5) with stages counted from the scalar end.
theorem propagate (G d : ℝ) (hG : 1 ≤ G) (hd : 0 ≤ d)
    (E : ℕ → ℝ) (hzero : E 0 = 0)
    (step : ∀ n, E (n + 1) ≤ G * (E n + d)) (n : ℕ) :
    E n ≤ n * G ^ n * d := by
  induction n with
  | zero => simp [hzero]
  | succ n ih =>
    have hp : 0 ≤ G := by linarith
    have hpow : 1 ≤ G ^ n := one_le_pow₀ hG
    have hmore : d ≤ G ^ n * d := by nlinarith
    calc
      E (n + 1) ≤ G * (E n + d) := step n
      _ ≤ G * (n * G ^ n * d + G ^ n * d) :=
        mul_le_mul_of_nonneg_left (add_le_add ih hmore) hp
      _ = _ := by rw [Nat.cast_succ, pow_succ]; ring

-- Sphere map, squared distance with denominators cleared.
-- a,b are squared parameter norms, c the inner product.
theorem sphere (a b c : ℝ) :
    ((1-a)*(1+b)-(1-b)*(1+a))^2 +
      4*(a*(1+b)^2+b*(1+a)^2-2*c*(1+a)*(1+b)) =
      4*(a+b-2*c)*(1+a)*(1+b) := by ring

-- Rational unit direction u, w = r u, x = inner product with the true root.
theorem line (x r : ℝ) : 1 - x^2 ≤ 1 - 2*r*x + r^2 := by
  nlinarith [sq_nonneg (r-x)]

-- Offset applied to the scaled numerator of a signed rational word.
theorem floor_gap (z : ℤ) (c : ℝ) (hc : 2*c ≤ 1) :
    c ≤ |(z : ℝ) + c| := by
  by_cases hz : 0 ≤ z
  · have hr : (0 : ℝ) ≤ z := by exact_mod_cast hz
    exact le_trans (by linarith : c ≤ (z : ℝ) + c) (le_abs_self _)
  · have hi : z ≤ -1 := by omega
    have hr : (z : ℝ) ≤ -1 := by exact_mod_cast hi
    exact le_trans (by linarith : c ≤ -((z : ℝ) + c)) (neg_le_abs _)

#print axioms propagate
#print axioms sphere
#print axioms line
#print axioms floor_gap
end BornCompile
