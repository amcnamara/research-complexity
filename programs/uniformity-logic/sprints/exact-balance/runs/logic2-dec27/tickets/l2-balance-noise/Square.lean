import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The strip argument with absolute errors. All scalars are masses
with a fixed reading retained. No division by that mass is used. -/
namespace BalanceNoise
open Finset

/-- The weak cut, start partition and two missing-step estimates
can have errors of either sign. -/
theorem starts (d a u f s h t hf nv ng nh ix b0 b1 e : ℝ)
    (hd : d = a + u + 2 * f)
    (ht : |t - (a - hf + ng)| ≤ e)
    (hs : |s - (t - ix + b0 + b1)| ≤ e)
    (hv : |nv - h| ≤ e) (hh : |nh - h| ≤ e) :
    |d - s - (u + (2*f - 3*h) + hf + (nv - ng) + ix + (nh - b0) + (h - b1))|
      ≤ 4*e := by
  rw [abs_le] at ht hs hv hh ⊢
  constructor <;> linarith

/-- Let v i be the mass of a middle indicator times delta minus
the middle residual. The selected outer expression has a unit
diagonal and the two tested residuals cost at most half a unit. -/
theorem diagonal (p v outer residual e : ℝ) (unit : p ≤ outer)
    (cheap : residual ≤ p/2) (tested : |v - (outer - residual)| ≤ e) :
    p/2 ≤ v + e := by
  rw [abs_le] at tested
  linarith

/-- Charge all outer substitutions with their fixed nonnegative
weights. The other two substitutions can have either sign of error. -/
theorem sum_rows {ι : Type} [Fintype ι] (w p v err : ι → ℝ)
    (delta z q zz e₁ e₂ : ℝ) (hz : 0 ≤ z) (hzz : 0 ≤ zz)
    (hw : ∀ i, 0 ≤ w i)
    (row : ∀ i, 0 < w i → p i / 2 ≤ v i + err i)
    (first : |delta - ((∑ i, w i * p i) - z)| ≤ e₁)
    (second : |q - ((∑ i, w i * v i) + zz)| ≤ e₂) :
    delta / 2 ≤ q + e₁ / 2 + e₂ + ∑ i, w i * err i := by
  have aux : ∀ i, w i * p i / 2 ≤ w i * v i + w i * err i := by
    intro i
    rcases (hw i).eq_or_lt with h | h
    · simp [← h]
    rw [mul_div_assoc, ← mul_add]
    exact mul_le_mul_of_nonneg_left (row i h) (hw i)
  have all := sum_le_sum (s := univ) (fun i _ => aux i)
  simp_rw [div_eq_mul_inv] at all
  rw [← sum_mul, ← div_eq_mul_inv, sum_add_distrib] at all
  rw [abs_le] at first second
  linarith

theorem short (b d dd e : ℝ) (hb : 0 ≤ b) (hd : 0 ≤ d)
    (heavy : 3*d ≤ dd + e) : (d-b)/2 ≤ dd-2*d+b+e := by
  linarith

/-- q₀ is the designated score. Only an upper bound on it is needed. -/
theorem scalar (q₀ q p g u a b : ℝ)
    (id : p = q + g) (hp : 0 ≤ p) (h : g/2 ≤ q + a)
    (diff : |q-q₀| ≤ b) (upper : q₀ ≤ u)
    (ha : 0 ≤ a) :
    p ≤ 3*(u+b) + 2*a ∧ |g| ≤ 2*(u+b+a) ∧ -(2*a/3+b) ≤ q₀ := by
  have hb := (abs_nonneg _).trans diff
  rw [abs_le] at diff
  rw [abs_le]
  constructor
  · linarith
  constructor
  · constructor <;> linarith
  · linarith

#print axioms starts
#print axioms diagonal
#print axioms sum_rows
#print axioms short
#print axioms scalar
end BalanceNoise
