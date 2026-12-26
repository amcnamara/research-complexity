import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Scalar steps in blocks.md (1) and large.md (4)–(6).
The frequencies, conditional distributions and adaptive simulation
are inputs to these lemmas. -/

namespace SingleSetting

open Real

/-- Weighted sum for the five possible inner products. -/
noncomputable def kernel (x : ℝ) : ℝ :=
  (exp (-(8*x)) + 12*exp (-(4*x)) + 30 + 12*exp (4*x) + exp (8*x)) / 56
  - 2 * ((20*exp (-(4*x)) + 30 + 20*exp (4*x)) / 70)
  + (exp (-(8*x)) + 16*exp (-(4*x)) + 36 + 16*exp (4*x) + exp (8*x)) / 70

theorem twice (x : ℝ) : exp (2*x) = exp x ^ 2 := by
  rw [two_mul, exp_add, sq]

theorem cancellation (x : ℝ) :
    kernel x = 9/280 * (exp (2*x) - exp (-(2*x))) ^ 4 := by
  have h4 : exp (4*x) = exp (2*x) ^ 2 := by
    rw [← twice, show (2:ℝ)*(2*x) = 4*x by ring]
  have h8 : exp (8*x) = exp (2*x) ^ 4 := by
    rw [show (8:ℝ)*x = 2*(4*x) by ring, twice, h4]
    ring
  unfold kernel
  rw [exp_neg, exp_neg, exp_neg, h4, h8]
  have hp : exp (2*x) ≠ 0 := (exp_pos _).ne'
  field_simp
  ring

/-- A uniform fourth-power bound on the mean squared density difference. -/
theorem kernel_bound {x : ℝ} (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    kernel x ≤ 9/280 * (4 * exp 2) ^ 4 * x ^ 4 := by
  have hn : 0 ≤ exp (2*x) - exp (-(2*x)) :=
    sub_nonneg.mpr (exp_le_exp.mpr (by linarith))
  have ht : exp (2*x) - exp (-(2*x)) ≤ (4 * exp 2) * x := by
    calc
      _ = exp (2*x) * (1 - exp (-(4*x))) := by
        rw [mul_sub, mul_one, ← exp_add, show 2*x + -(4*x) = -(2*x) by ring]
      _ ≤ exp 2 * (4*x) := by
        apply mul_le_mul (exp_le_exp.mpr (by linarith))
        · linarith [add_one_le_exp (-(4*x))]
        · exact sub_nonneg.mpr (exp_le_one_iff.mpr (by linarith))
        · exact (exp_pos _).le
      _ = _ := by ring
  rw [cancellation, mul_assoc, ← mul_pow]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hn ht _) (by norm_num)

/-- The allowed range of r and x yields admissible damping. -/
theorem rates {r x : ℝ} (hr : 0 < r) (hr' : r ≤ 1/4)
    (hl : 1/2 + r ≤ x) (hu : x ≤ 1 + r) :
    1 ≤ r + 1/x ∧ 1 ≤ 2*r + 1/x ∧ 2*r + 1/x ≤ 2 := by
  have hx : 0 < x := by linarith
  have low : 1 ≤ r + 1/x := by
    rw [← sub_le_iff_le_add', le_div_iff₀ hx]
    nlinarith [mul_nonneg (show 0 ≤ 1 - r by linarith)
      (show 0 ≤ 1 + r - x by linarith)]
  refine ⟨low, by linarith, ?_⟩
  rw [← le_sub_iff_add_le', div_le_iff₀ hx]
  nlinarith [mul_nonneg (show 0 ≤ 2 - 2*r by linarith)
    (show 0 ≤ x - (1/2 + r) by linarith), mul_le_mul_of_nonneg_right hr' hr.le]

/-- The two common slow terms leave exactly the fast nonlinear residual.
u and w stand for the slow and fast exponential values. -/
theorem response {x : ℝ} (hx : 0 < x) (r v u w : ℝ)
    (h : x = 3/4 + r - v/8) :
    (1 - (((r + 1/x) * u - r*w) / ((r + 1/x) - r))) / 4 =
    (1 - (1 + r * (3/4+r))*u)/4 + (r/32)*u*v + r*x*w/4 := by
  rw [add_sub_cancel_left, div_div_eq_mul_div, div_one]
  field_simp
  rw [h]
  ring

/-- Even two exchanged blocks together use at most half the common mean. -/
theorem background {M b ℓ u : ℝ} (hb : 0 ≤ b) (hM : b ≤ M)
    (hℓ : ℓ ≤ 16) (hu : 0 ≤ u) (hu' : u ≤ 1) :
    b/2 ≤ M - ℓ * (b/32) * u := by
  have hk : ℓ * (b / 32) * u ≤ 16 * (b / 32) * 1 :=
    mul_le_mul (mul_le_mul_of_nonneg_right hℓ (by positivity)) hu' hu (by positivity)
  linarith

#print axioms cancellation
#print axioms kernel_bound
#print axioms rates
#print axioms response
#print axioms background

end SingleSetting
