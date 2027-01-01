import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace MixtureTriples

/-- Eight times the number of triples in a component of size n+3,
    after multiplying out the denominator 3. -/
theorem one_component (n : ℕ) :
    4 * (n+3) * (n+2) * (n+1) ≤ 15 * 2^(n+2) := by
  match n with
  | 0 | 1 => decide
  | n+2 =>
    induction n with
    | zero => decide
    | succ n ih =>
      calc
        _ ≤ 2 * (4 * (n+2+3) * (n+2+2) * (n+2+1)) := by
          nlinarith [Nat.zero_le (n^3), Nat.zero_le (n^2)]
        _ ≤ 2 * (15 * 2^(n+2+2)) := Nat.mul_le_mul_left 2 ih
        _ = _ := by rw [show n.succ+2+2 = n+2+2+1 by omega, pow_succ]; ring

/-- The component budgets combine multiplicatively. -/
theorem merge (a b x y : ℕ) (hx : 2 ≤ x) (hy : 2 ≤ y)
    (ha : 8 * a ≤ 5 * x) (hb : 8 * b ≤ 5 * y) :
    8 * (a+b) ≤ 5 * (x*y) := by
  nlinarith [Nat.mul_le_mul_right y hx, Nat.mul_le_mul_left x hy]

noncomputable def g (a : ℝ) : ℝ := (a-1)*(a-2)/2
noncomputable def pairs (a : ℝ) : ℝ := a*(a-1)/2
noncomputable def triples (a : ℝ) : ℝ := a*(a-1)*(a-2)/6
noncomputable def base (m : ℝ) : ℝ := (m-3)*(m-4)/6

theorem paired (a b : ℝ) :
    2*(triples a + triples b) =
      (a+b-2)*(g a + g b - base (a+b)) := by
  unfold g triples base
  ring

theorem large_forecast (a b m : ℝ) (hm : 2 < m) :
    g a + g b =
      base m + 2*(triples a + triples b)/(m-2) +
      (a+b-m)*((a+b+m-7)/6 +
        (((a+b)^2-(a+b))/6 - (pairs a + pairs b))/(m-2)) := by
  rw [paired]
  have h : m-2 ≠ 0 := ne_of_gt (sub_pos.mpr hm)
  unfold g base pairs
  field_simp
  ring

theorem small_forecast (a b m : ℝ) :
    g a + g b = 2-m + (pairs a + pairs b) + (a+b-m)*(-1) := by
  unfold g pairs
  ring

theorem integer_base (m : ℕ) : 0 ≤ base m := by
  unfold base
  rcases le_or_gt m 3 with h | h
  · have hs : (m : ℝ) ≤ 3 := by exact_mod_cast h
    exact div_nonneg (mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)) (by norm_num)
  · have hs : (4:ℝ) ≤ m := by exact_mod_cast (show 4 ≤ m by omega)
    exact div_nonneg (mul_nonneg (by linarith) (by linarith)) (by norm_num)

/-- A signed term on three positions is paid for whenever the first
    position has the wrong count. -/
theorem paid (u v cap : ℝ) (hu : |u| ≤ 2) (hv : |v| ≤ 2 * cap^2)
    (wrong : Prop) [Decidable wrong] (ok : ¬wrong → u = 0) :
    0 ≤ u * v + (if wrong then 4 * cap^2 else 0) := by
  by_cases h : wrong
  · rw [if_pos h]
    have hm := mul_le_mul hu hv (abs_nonneg _) (by norm_num)
    rw [← abs_mul] at hm
    linarith [(abs_le.mp hm).1]
  · rw [if_neg h, ok h, zero_mul, zero_add]

/-- Gap of the three scores when the true count is two.
    Negating a exchanges zero with two. -/
theorem outer_score (h w : ℝ) (hh : 0 ≤ h) (hw : 0 ≤ w) :
    (h-(h+w)/2) - 0 ≥ (h-w)/2 ∧
    (h-(h+w)/2) - (-h-(h+w)/2) ≥ (h-w)/2 := by
  constructor <;> linarith

theorem inner_score (h a w : ℝ) (ha : |a| ≤ w) :
    0 - (a-(h+w)/2) ≥ (h-w)/2 ∧
    0 - (-a-(h+w)/2) ≥ (h-w)/2 := by
  obtain ⟨hl, hr⟩ := abs_le.mp ha
  constructor <;> linarith

/-- The budget spent at each position by the absolute-value lift.
    The b*w term cancels the penalty on the two outer scores in aggregate. -/
theorem support_payment (d w a r b vp vn : ℝ) (total : vp+vn=d-b) :
    b*(r-w) + vp*(r-a) + vn*(r+a) = d*r - (vp-vn)*a - b*w := by
  rw [show d = vp + vn + b by linarith]
  ring

theorem masses (h w x y : ℝ) :
    (h - (h-w)/2)*x + (h-w)/2*y = w*x + (h-w)/2*(x+y) := by ring

#print axioms one_component
#print axioms merge
#print axioms paired
#print axioms large_forecast
#print axioms small_forecast
#print axioms integer_base
#print axioms paid
#print axioms outer_score
#print axioms inner_score
#print axioms support_payment
#print axioms masses
end MixtureTriples
