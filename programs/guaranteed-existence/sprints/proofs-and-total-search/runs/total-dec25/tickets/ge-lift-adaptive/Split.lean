import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Correlated law. The number of auxiliary ninths can be just four or six. -/
namespace CorrelatedLaw
noncomputable section

/-- Scalar combination from (25) to (27). All heights are in units of h.
Use the alternatives g, four ninths, six ninths with weights p, 1-3p, 2p. -/
theorem split (U : ℝ → ℝ) (a g y p V : ℝ)
    (p0 : 0 ≤ p) (p1 : p ≤ 1/4)
    (ag : g ≤ a) (g0 : 0 ≤ g) (a0 : 7/9 ≤ a) (a1 : a ≤ 1)
    (y0 : 0 < y) (eq : y = a-4/9-p*g)
    (sub : ∀ x t, 0 ≤ x → 0 ≤ t → x+t ≤ 1 → U (x+t) ≤ U x + U t)
    (pay : ∀ x, 0 ≤ x → x ≤ 1 → y * U x + x * V ≤ x + y) :
    U a + V ≤ p * U g + 4 * U (1/9) + 2 := by
  have two : U (2/9) ≤ 2 * U (1/9) := by
    have z := sub (1/9) (1/9) (by norm_num) (by norm_num) (by norm_num)
    rw [show (1:ℝ)/9+1/9=2/9 by norm_num] at z
    linarith
  have four : U (4/9) ≤ 4 * U (1/9) := by
    have z := sub (2/9) (2/9) (by norm_num) (by norm_num) (by norm_num)
    rw [show (2:ℝ)/9+2/9=4/9 by norm_num] at z
    linarith
  have six : U (6/9) ≤ 6 * U (1/9) := by
    have z := sub (4/9) (2/9) (by norm_num) (by norm_num) (by norm_num)
    rw [show (4:ℝ)/9+2/9=6/9 by norm_num] at z
    linarith
  have branch (x B : ℝ) (hx : 0 ≤ x) (xa : x ≤ a) (bound : U x ≤ B) :
      y * U a + (a-x) * V ≤ y * B + (a-x) + y := by
    have s := sub (a-x) x (by linarith) hx (by linarith)
    rw [sub_add_cancel] at s
    have t : U a ≤ U (a-x) + B := by linarith
    linarith only [mul_le_mul_of_nonneg_left t y0.le, pay (a-x) (by linarith) (by linarith)]
  have h := mul_le_mul_of_nonneg_left (branch g _ g0 ag le_rfl) p0
  have j := mul_le_mul_of_nonneg_left (branch (4/9) _ (by norm_num) (by linarith) four)
    (show 0 ≤ 1-3*p by linarith)
  have k := mul_le_mul_of_nonneg_left (branch (6/9) _ (by norm_num) (by linarith) six)
    (show 0 ≤ 2*p by linarith)
  apply le_of_mul_le_mul_left _ y0
  linarith only [h, j, k, congrArg (fun t => t*V) eq, eq]

/-- A cap at a slightly lower height detects all the small hits in (17).
All sums here have been divided by hN. -/
theorem smallHits (a b short clipped δ : ℝ)
    (lower : (1-δ)*a + δ*short ≤ clipped)
    (price : clipped-b ≤ 1-δ) :
    δ*short ≤ (1-δ)*(1-(a-b))+δ*b := by
  linarith

/-- Lower bound on a tiny tail score via k pieces and a bounded remainder.
M bounds the drop at four ninths and B prices a single remainder. -/
theorem tail (x M B k g : ℝ) (L : 0 ≤ M+B) (g0 : 0 < g)
    (copies : 2/9 ≤ k*g) (bound : -M ≤ k*x + B) :
    -(9/2)*(M+B)*g ≤ x := by
  have kp : 0 < k := pos_of_mul_pos_left (by linarith : 0 < k*g) g0.le
  apply le_of_mul_le_mul_left _ kp
  linarith only [bound, mul_le_mul_of_nonneg_left copies L]

end
end CorrelatedLaw

#print axioms CorrelatedLaw.split
#print axioms CorrelatedLaw.smallHits
#print axioms CorrelatedLaw.tail
