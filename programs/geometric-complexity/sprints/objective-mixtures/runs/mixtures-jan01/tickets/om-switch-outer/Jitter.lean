import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SwitchJitter
open Finset

/-- Different choices of a sample at each end of an adjacent pair.
    x and y are already multiplied by the appropriate q powers. -/
theorem compare (x y a b q t e : ℝ) (hq : 0 ≤ q) (ht : 0 < t)
    (le : q ≤ t) (he : 0 ≤ e)
    (xp : x ≤ a+e) (yp : b-e ≤ y) (same : t*y ≤ q*x) :
    b ≤ (q/t)*a+2*e := by
  apply le_of_mul_le_mul_left _ ht
  rw [mul_add, ← mul_assoc, mul_div_cancel₀ _ ht.ne']
  nlinarith [mul_le_mul_of_nonneg_left xp hq, mul_le_mul_of_nonneg_left yp ht.le,
    mul_le_mul_of_nonneg_right le he]

theorem forceZero (u B b e : ℝ) (hu : 0 ≤ u) (hb : b ≤ B)
    (hp : 0 < B) (sm : u + 2*e < 1) :
    u*b+2*(e*B) < B := by
  nlinarith [mul_le_mul_of_nonneg_left hb hu, mul_lt_mul_of_pos_right sm hp]

theorem step (a B q t x : ℝ) (ha : a ≤ B) (hb : 0 ≤ B)
    (hq : 0 ≤ q) (ht : t = 1-(1-q)/2) (hu : q ≤ 1)
    (hx : x ≤ (1-q)/8) :
    a-2*(1-q)*B ≤ q*t*a-2*x*B := by
  have le : 0 ≤ 1-q*t := by nlinarith [mul_le_mul_of_nonneg_left (show t ≤ 1 by linarith) hq]
  have small : 1-q*t+2*x ≤ 2*(1-q) := by nlinarith [sq_nonneg (1-q)]
  nlinarith [mul_le_mul_of_nonneg_right small hb, mul_le_mul_of_nonneg_left ha le]

theorem interval (J : ℕ) (b : ℕ → ℝ) (B e : ℝ)
    (zero : b 0 = B)
    (lower : ∀ m < J, b m - e ≤ b (m+1)) :
    B-J*e ≤ b J := by
  induction J with
  | zero => simp [zero]
  | succ J ih =>
    have h := ih fun m hm => lower m (by omega)
    rw [Nat.cast_succ]
    linarith [lower J (by omega)]

/-- A bound on the error at one interpolation node, already accounting
    for the weighting factor in the polynomial. -/
theorem node (M q e a b c : ℝ)
    (hM : 0 ≤ M) (hu : q ≤ 1)
    (lo : (1-2*e)*M ≤ a) (hi : a ≤ M)
    (lw : (1-e) ≤ q) (hb : b = q*M)
    (hc : |c| ≤ 192) :
    |c*(a-b)| ≤ 384*e*M := by
  have h : |a-b| ≤ 2*e*M := by
    rw [abs_le]
    constructor <;> nlinarith [mul_le_mul_of_nonneg_right lw hM,
      mul_le_mul_of_nonneg_right hu hM]
  rw [abs_mul]
  linarith [mul_le_mul_of_nonneg_right hc (abs_nonneg (a-b))]

theorem extrapolate {d : ℕ} (f : Fin d → ℝ) (M z x : ℝ)
    (hm : 0 < M) (hx : (d:ℝ)*512*x = 1) (form : z-M = ∑ i, f i)
    (h : ∀ i, |f i| ≤ 384*x*M) : 0 < z := by
  have b := sum_le_sum (s := univ) fun i _ => (abs_le.mp (h i)).1
  rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, ← form] at b
  linarith [congrArg (fun t : ℝ => t*M) hx]

#print axioms compare
#print axioms forceZero
#print axioms step
#print axioms interval
#print axioms node
#print axioms extrapolate
end SwitchJitter
