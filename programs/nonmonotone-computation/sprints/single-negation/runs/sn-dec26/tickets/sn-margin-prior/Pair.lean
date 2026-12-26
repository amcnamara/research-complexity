import Mathlib.Data.Complex.Exponential
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The finite score and price inequalities of pair.md. -/
noncomputable section
open Finset
namespace Directed

theorem dyadic (d g t : ℝ) (hd : 0 < d)
    (lo : g ≤ 4 * d * t) (hi : 2 * d * t ≤ g) :
    g^2 / d / 8 ≤ t * g - t^2 * d := by
  rw [div_div, div_le_iff₀ (by linarith : 0 < d * 8)]
  have h := mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)
  have h' := mul_nonneg (by linarith : (0:ℝ) ≤ d*t) (by linarith : (0:ℝ) ≤ g)
  nlinarith [h, h']

variable {ι : Type} [Fintype ι]

theorem scoreToMoment (p z : ι → ℝ) (a : ℝ)
    (prob : ∀ i, 0 ≤ p i) (mass : ∑ i, p i = 1)
    (bound : ∀ i, |z i| ≤ 1)
    (score : a ≤ ∑ i, p i * (z i - (z i)^2)) :
    ∑ i, p i * Real.exp (-z i) ≤ Real.exp (-a) := by
  have h : ∑ i, p i * Real.exp (-z i) ≤
      ∑ i, (p i - p i * (z i - (z i)^2)) := by
    refine sum_le_sum ?_
    intro i _
    have hz := (le_abs_self _).trans (Real.abs_exp_sub_one_sub_id_le
      (show |-z i| ≤ 1 by rw [abs_neg]; exact bound i))
    have hz' : Real.exp (-z i) ≤ 1 - (z i - (z i)^2) := by nlinarith
    simpa only [mul_sub, mul_one] using mul_le_mul_of_nonneg_left hz' (prob i)
  rw [sum_sub_distrib, mass] at h
  linarith [Real.add_one_le_exp (-a)]

/-- Endpoints are indexed in block order. The positive-cut drops are cᵢ. -/
theorem three (e a₁ a₂ a₃ b₁ b₂ b₃ c₁ c₂ c₃ : ℝ)
    (h₁ : 1/3 + 2*e ≤ c₁ + b₁ - a₁)
    (h₂ : 1/3 + 2*e ≤ c₂ + b₂ - a₂)
    (h₃ : 1/3 + 2*e ≤ c₃ + b₃ - a₃) :
    6*e + (a₁ + (a₂-b₁) + (a₃-b₂) + (1-b₃)) ≤ c₁+c₂+c₃ := by
  linarith

/-- Includes drops of the wrong sign. -/
theorem single (g d t : ℝ) (t0 : 0 ≤ t) (d0 : 0 ≤ d) (cap : g ≤ d) :
    2*t*g ≤ t^2*d + (max g 0)^2 / d := by
  rcases eq_or_lt_of_le d0 with h|h
  · subst d
    simp only [mul_zero, div_zero, add_zero]
    exact mul_nonpos_of_nonneg_of_nonpos (by linarith) cap
  rw [← sub_le_iff_le_add', le_div_iff₀ h]
  rcases le_total g 0 with a|a
  · rw [max_eq_right a]
    have ht := mul_nonpos_of_nonneg_of_nonpos (by linarith : 0 ≤ 2*t) a
    have hb := mul_nonneg (sq_nonneg t) d0
    have hw := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (ht.trans hb)) d0
    linarith
  · rw [max_eq_left a]
    nlinarith [sq_nonneg (t*d-g)]

theorem aggregate (w g d : ι → ℝ) (p : ∀ i, 0 ≤ w i)
    (nd : ∀ i, 0 ≤ d i) (cap : ∀ i, g i ≤ d i)
    (a : ℝ) (ha : 0 < a) (gap : a ≤ ∑ i, w i * g i) :
    a^2 ≤ (∑ i, w i * d i) * ∑ i, w i * ((max (g i) 0)^2 / d i) := by
  let D := ∑ i, w i * d i
  have hD : 0 < D := lt_of_lt_of_le ha (gap.trans
    (sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (cap i) (p i)))
  let t := a / D
  have ht : 0 ≤ t := (div_pos ha hD).le
  have h := sum_le_sum (s := univ) (fun i _ =>
    mul_le_mul_of_nonneg_left (single (g i) (d i) t ht (nd i) (cap i)) (p i))
  simp_rw [mul_add, mul_left_comm (w _) (2 * t), mul_left_comm (w _) (t ^ 2)] at h
  rw [sum_add_distrib, ← mul_sum, ← mul_sum] at h
  have g' := (mul_le_mul_of_nonneg_left gap (by linarith : 0 ≤ 2*t)).trans h
  have eq : t * D = a := div_mul_cancel₀ a hD.ne'
  let I := ∑ i, w i * ((max (g i) 0)^2 / d i)
  change 2 * t * a ≤ t^2 * D + I at g'
  change a^2 ≤ D * I
  calc
    a^2 = (2*t*a - t^2*D)*D := by rw [← eq]; ring
    _ ≤ I*D := mul_le_mul_of_nonneg_right (by linarith) hD.le
    _ = D*I := mul_comm _ _

/-- Sheshadri's single test, keeping the two nonnegative remainders. -/
theorem prefixGap (b w x u v : ℝ) :
    (u + (w-b)*(1-u)) - (v + (x-b)*(1-v)) =
      (u-v) - (x-b) + (w-b)*(1-u) + (x-b)*v := by ring


/-- A product pair disagrees at least half as often as the smaller marginal sum. -/
theorem productFloor (q r d : ℝ) (a0 : 0 ≤ q+r) (a2 : q+r ≤ 2) (lo : d ≤ q+r) (hi : d ≤ 2-q-r) :
    d ≤ 2*((q-r) + 2*r*(1-q)) := by
  rcases le_total (q+r) 1 with a|a
  · nlinarith [sq_nonneg (q-r)]
  · nlinarith [sq_nonneg (q-r)]

theorem productPrice (g d B e : ℝ) (hd : 0 < d) (hb : 0 ≤ B)
    (floor : d ≤ 2*(g+2*B)) (e0 : 0 ≤ e) (e1 : e ≤ 1) :
    e*(g-e*B) ≤ (9/4)*((max g 0)^2 / d) := by
  rcases le_total g 0 with h|h
  · rw [max_eq_right h, zero_pow (by decide : 2 ≠ 0), zero_div, mul_zero]
    exact mul_nonpos_of_nonneg_of_nonpos e0 (sub_nonpos.mpr (h.trans (mul_nonneg e0 hb)))
  rw [max_eq_left h, ← mul_div_assoc, le_div_iff₀ hd]
  have hm : e*(g-e*B) ≤ 3/2*e*g - e^2*d/4 := by
    have h₁ := mul_le_mul_of_nonneg_left floor (sq_nonneg e)
    have h₂ := mul_le_mul_of_nonneg_left e1 (mul_nonneg e0 h)
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hm hd.le, sq_nonneg (e*d-3*g)]

theorem productTransfer (g d B b e : ℝ)
    (joint : g + 2*b ≤ d) (floor : d ≤ 2*(g+2*B)) (e0 : 0 ≤ e) :
    g-e*B ≤ (1+e/4)*g - e*b/2 := by
  nlinarith [mul_le_mul_of_nonneg_left (joint.trans floor) e0]

#print axioms productFloor
#print axioms productPrice
#print axioms productTransfer

#print axioms prefixGap
#print axioms dyadic
#print axioms scoreToMoment
#print axioms three
#print axioms single
#print axioms aggregate
end Directed
