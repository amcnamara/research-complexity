import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! The exact two-pair representation and the local squares paying its reserve. -/
namespace ConsecutiveRoot
open Finset

def squareA (x z : ℝ) := (2-4*x-z)^2+(1-4*x)^2*z^2
def squareB (x z : ℝ) := (1-z+2*x*z)^2+(2*x*z)^2

theorem change (x z : ℝ) :
    squareA x z - 2*squareB x z = 2*(1+8*x*(x-1)) := by
  unfold squareA squareB
  ring

theorem error (x z : ℝ) :
    2*(1-z)^2+12*x^2*z^2-squareB x z = (1-z-2*x*z)^2 := by
  unfold squareB
  ring

theorem cross (u v : ℝ) (hu : -2 ≤ u ∧ u ≤ 2)
    (hv : v ≤ -1 ∨ v = 0 ∨ 1 ≤ v) : 0 ≤ 4*v^2+2*u*v := by
  rcases hv with h|h|h
  · nlinarith [mul_nonneg_of_nonpos_of_nonpos
      (show 2*v+u ≤ 0 by linarith) (show v ≤ 0 by linarith)]
  · rw [h]; norm_num
  · nlinarith [mul_nonneg (show 0 ≤ 2*v+u by linarith) (show 0 ≤ v by linarith)]

theorem digitSum (v : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ range n, (8:ℝ)^i*v i)^2 -
      (3/7:ℝ)*(∑ i ∈ range n, (8:ℝ)^(2*i)*(v i)^2) =
    (∑ j ∈ range n, ((4/7:ℝ)*8^j*(v j)^2 +
      ∑ i ∈ range j, (8:ℝ)^(i+j)*(4*(v j)^2+2*v i*v j))) := by
  have geo (j : ℕ) : (∑ i ∈ range j, (8:ℝ)^i) = (8^j-1)/7 := by
    induction j with
    | zero => simp
    | succ j h => rw [sum_range_succ, h, pow_succ]; ring
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ, sum_range_succ, ← ih]
    have step (i : ℕ) :
        (8:ℝ)^(i+n)*(4*(v n)^2+2*v i*v n) =
        (8:ℝ)^i*(4*8^n*(v n)^2)+(8:ℝ)^i*v i*(2*8^n*v n) := by
      rw [pow_add]; ring
    simp_rw [step, sum_add_distrib, ← sum_mul]
    rw [geo, show 2*n = n+n by omega, pow_add]
    ring

theorem baseline (d s L : ℝ) :
    1+8*(L*d)*(L*d-1)-(L*d)^2 =
      1+7*L^2*(d^2-(3/7)*s)+(3*L^2-8*L)*s+8*L*(s-d) := by ring

theorem reserve (x z R : ℝ) :
    squareA x z - 2*R*squareB x z =
      2*((1+8*x*(x-1)-x^2) +
        (x^2-(R-1)*(2*(1-z)^2+12*x^2*z^2)) + (R-1)*(1-z-2*x*z)^2) := by
  unfold squareA squareB
  ring

#print axioms change
#print axioms error
#print axioms cross
#print axioms digitSum
#print axioms baseline
#print axioms reserve
end ConsecutiveRoot
