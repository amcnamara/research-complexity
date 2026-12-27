import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! A finite certificate for the report converse. All logarithms are natural. -/
namespace ReadGap
open Real Finset

/-- Uniform quadratic remainder on the interval of likelihood weights. -/
lemma tangent (x y : ℝ) (px : 0 < x) (py : 0 < y) (ux : x ≤ 1) (uy : y ≤ 1) :
    log x - log y ≤ (x-y)/y - (x-y)^2/4 := by
  have sx := sqrt_pos.mpr px
  have sy := sqrt_pos.mpr py
  have h := log_le_sub_one_of_pos (div_pos sx sy)
  rw [log_div sx.ne' sy.ne', log_sqrt px.le, log_sqrt py.le] at h
  have factor : x - y = (√x - √y) * (√x + √y) := by
    nlinarith [sq_sqrt px.le, sq_sqrt py.le]
  have small : (√x + √y)^2 ≤ 4 := by
    nlinarith [sqrt_le_one.mpr ux, sqrt_le_one.mpr uy,
      mul_nonneg (sub_nonneg.mpr (sqrt_le_one.mpr ux)) (sub_nonneg.mpr (sqrt_le_one.mpr uy))]
  have rem : (x-y)^2/4 ≤ (√x - √y)^2/y := by
    calc
      _ = (√x - √y)^2 * (√x + √y)^2 / 4 := by rw [factor, mul_pow]
      _ ≤ (√x - √y)^2 := by
        linarith [mul_le_mul_of_nonneg_left small (sq_nonneg (√x - √y))]
      _ ≤ _ := (le_div_iff₀ py).mpr (mul_le_of_le_one_right (sq_nonneg _) uy)
  have ratio : √x / √y = (√x * √y) / y := by
    apply (div_eq_div_iff sy.ne' py.ne').mpr
    rw [mul_assoc, ← pow_two, sq_sqrt py.le]
  calc
    _ ≤ 2*(√x / √y - 1) := by linarith only [h]
    _ = (x-y)/y - (√x - √y)^2/y := by
      rw [ratio, ← sub_div]
      field_simp
      nlinarith [sq_sqrt px.le, sq_sqrt py.le]
    _ ≤ _ := sub_le_sub_left rem _

/-- The reciprocal odds r concerns the less likely bit. The loss
probability p can be on either side of one half. -/
theorem site (p r : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) (pr : 0 ≤ r) (ur : r ≤ 1)
    (odds : p*(1-p) = r/(1+r)^2) :
    r/64 ≤ log (1-p/2) + p*log 2 := by
  have my : 0 < 1-p/2 := by linarith
  have uy : 1-p/2 ≤ 1 := by linarith
  have a := tangent 1 (1-p/2) one_pos my le_rfl uy
  have b := tangent (2:ℝ)⁻¹ (1-p/2) (by norm_num) my (by norm_num) uy
  rw [log_one] at a
  rw [log_inv] at b
  have low : r/4 ≤ p*(1-p) := by
    rw [odds]
    apply div_le_div_of_nonneg_left pr (by positivity)
    nlinarith
  have cancel : (1-p)*((1-(1-p/2))/(1-p/2))+p*((2⁻¹-(1-p/2))/(1-p/2)) = 0 := by
    rw [← mul_div_assoc, ← mul_div_assoc, ← add_div]
    ring
  linarith only [mul_le_mul_of_nonneg_left a (sub_nonneg.mpr hi),
    mul_le_mul_of_nonneg_left b lo, cancel, low]

variable {Ω I : Type} [Fintype Ω] [Fintype I]

/-- Use with the actual conditional moment at one leaf, then with
the common codebook bound on the average of all leaf moments. -/
theorem meanLog (w a : Ω → ℝ) (K : ℝ) (hw : ∀ j, 0 ≤ w j)
    (mass : ∑ j, w j = 1) (ha : ∀ j, 0 < a j)
    (pk : 0 < K) (budget : ∑ j, w j * a j ≤ K) :
    ∑ j, w j * log (a j) ≤ log K := by
  have step (j : Ω) :
      w j * log (a j) ≤ w j * log K + (w j * a j * K⁻¹ - w j) := by
    have h := log_le_sub_one_of_pos (div_pos (ha j) pk)
    rw [log_div (ha j).ne' pk.ne', div_eq_mul_inv] at h
    linarith only [mul_le_mul_of_nonneg_left h (hw j)]
  have h := sum_le_sum (s := univ) (fun j _ => step j)
  rw [sum_add_distrib, ← sum_mul, sum_sub_distrib, ← sum_mul, mass, one_mul] at h
  linarith only [h, mul_le_mul_of_nonneg_right budget (inv_nonneg.mpr pk.le),
    mul_inv_cancel₀ pk.ne']

/-- At one leaf j indexes the revealed outside word, w its posterior mass,
and a its distance weight. On the remaining independent set, p is the
conditional bit error and r the reciprocal of the larger posterior odds.
A bounds the leaf moment of the total distance weight. -/
theorem leaf (w a : Ω → ℝ) (p r : Ω → I → ℝ) (A : ℝ)
    (hw : ∀ j, 0 ≤ w j) (mass : ∑ j, w j = 1)
    (ha : ∀ j, 0 < a j) (pa : 0 < A)
    (lo : ∀ j i, 0 ≤ p j i) (hi : ∀ j i, p j i ≤ 1)
    (pr : ∀ j i, 0 ≤ r j i) (ur : ∀ j i, r j i ≤ 1)
    (odds : ∀ j i, p j i*(1-p j i) = r j i/(1+r j i)^2)
    (moment : ∑ j, w j * (a j * ∏ i, (1-p j i/2)) ≤ A) :
    ∑ j, w j * (∑ i, r j i/64) ≤
      log A + ∑ j, w j * ((∑ i, p j i)*log 2 - log (a j)) := by
  have hp (j : Ω) (i : I) : 0 < 1 - p j i/2 := by linarith [hi j i]
  have good (j : Ω) : 0 < ∏ i, (1-p j i/2) := prod_pos fun i _ => hp j i
  have localBound (j : Ω) :
      w j * (∑ i, r j i/64) ≤
        w j * log (a j * ∏ i, (1-p j i/2)) +
          w j * ((∑ i, p j i)*log 2 - log (a j)) := by
    rw [← mul_add]
    apply mul_le_mul_of_nonneg_left _ (hw j)
    rw [log_mul (ha j).ne' (good j).ne', log_prod _ _ (fun i _ => (hp j i).ne')]
    have h := sum_le_sum (s := univ) fun i _ =>
      site (p j i) (r j i) (lo j i) (hi j i) (pr j i) (ur j i) (odds j i)
    rw [sum_add_distrib, ← sum_mul] at h
    linarith only [h]
  have h := sum_le_sum (s := univ) fun j _ => localBound j
  rw [sum_add_distrib] at h
  exact h.trans (add_le_add_right
    (meanLog w _ A hw mass (fun j => mul_pos (ha j) (good j)) pa moment) _)

#print axioms site
#print axioms meanLog
#print axioms leaf
end ReadGap
