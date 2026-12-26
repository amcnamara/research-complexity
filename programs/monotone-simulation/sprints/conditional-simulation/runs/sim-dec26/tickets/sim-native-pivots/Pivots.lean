import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! Numerical inequalities for the pivotal count.
We index all local patterns where a derivative is one. Patterns belonging
to different derivatives have separate indices even when they overlap. -/
namespace NativePivots
open Finset
variable {ι : Type*}

/-- Product probability of a specified pattern with a ones and b zeros. -/
noncomputable def prob (a b : ℕ) (t : ℝ) : ℝ :=
  (1/2+t)^a * (1/2-t)^b

theorem pattern (a b : ℕ) {t : ℝ} (ht : t^2 ≤ 1/16)
    (small : 4 * ((a+b : ℕ) : ℝ) * t^2 ≤ 1/2) :
    prob a b 0 ≤ 2 * (Real.sqrt (prob a b t) * Real.sqrt (prob a b (-t))) := by
  have bern := one_add_mul_le_pow (a := -4*t^2) (by linarith) (a+b)
  have low : (1/2 : ℝ) ≤ (1 + -4*t^2)^(a+b) := by
    refine le_trans ?_ bern
    linarith
  have eq : prob a b t * prob a b (-t) = (prob a b 0)^2 * (1 + -4*t^2)^(a+b) := by
    unfold prob
    simp only [add_zero, sub_zero, sub_neg_eq_add, ← sub_eq_add_neg]
    rw [mul_mul_mul_comm, ← mul_pow, ← mul_pow, pow_add]
    rw [show ((1:ℝ)/2 + t) * (1/2 - t) = (1/2)^2 * (1 + -4*t^2) by ring,
        show ((1:ℝ)/2 - t) * (1/2 + t) = (1/2)^2 * (1 + -4*t^2) by ring]
    simp only [mul_pow, ← pow_mul, Nat.mul_comm 2]
    ring
  have hi : 0 ≤ 1/2+t := by nlinarith [sq_nonneg (t+1/2)]
  have lo : 0 ≤ 1/2-t := by nlinarith [sq_nonneg (t-1/2)]
  have up : 0 ≤ prob a b t := mul_nonneg (pow_nonneg hi _) (pow_nonneg lo _)
  rw [← Real.sqrt_mul up, eq]
  refine le_of_sq_le_sq ?_ (by positivity)
  rw [mul_pow, Real.sq_sqrt (mul_nonneg (sq_nonneg _) (by linarith))]
  nlinarith [mul_le_mul_of_nonneg_left low (sq_nonneg (prob a b 0))]

theorem opposed (s : Finset ι) (a b : ι → ℕ) {t : ℝ} (ht : t^2 ≤ 1/16)
    (small : ∀ i ∈ s, 4 * ((a i + b i : ℕ) : ℝ) * t^2 ≤ 1/2) :
    (∑ i ∈ s, prob (a i) (b i) 0)^2 ≤
      4 * (∑ i ∈ s, prob (a i) (b i) t) * ∑ i ∈ s, prob (a i) (b i) (-t) := by
  have nn (w : ℝ) (h : w^2 ≤ 1/16) (i : ι) : 0 ≤ prob (a i) (b i) w := by
    have hi : 0 ≤ 1/2+w := by nlinarith [sq_nonneg (w+1/2)]
    have lo : 0 ≤ 1/2-w := by nlinarith [sq_nonneg (w-1/2)]
    exact mul_nonneg (pow_nonneg hi _) (pow_nonneg lo _)
  have nonneg := nn t ht
  have nonneg' := nn (-t) (by simpa using ht)
  have h := sum_le_sum (s := s) fun i hi => pattern (a i) (b i) ht (small i hi)
  rw [← mul_sum] at h
  have hc := h.trans (mul_le_mul_of_nonneg_left
    (Real.sum_sqrt_mul_sqrt_le s nonneg nonneg') (by norm_num))
  have hf := (sq_le_sq₀ (sum_nonneg (s := s) fun i _ => nn 0 (by norm_num) i)
    (by positivity)).mpr hc
  rw [mul_pow, mul_pow, Real.sq_sqrt (sum_nonneg fun i _ => nonneg i),
    Real.sq_sqrt (sum_nonneg fun i _ => nonneg' i)] at hf
  nlinarith

#print axioms pattern
#print axioms opposed

/-- A projection onto exposed bits must contain a fiber that pays for
the discard. The input inequalities are the exposed and conditional
live-cube mean bounds, with H = γ² R. -/
theorem paying_fiber (s : Finset ι) (w d g : ι → ℝ)
    (weights : ∀ i ∈ s, 0 < w i) (total : ∑ i ∈ s, w i = 1)
    {M H p D D' D₀ L : ℝ} (hm : 0 < M) (hp : 0 ≤ p) (hd : 0 ≤ D₀)
    (budget : p * D' ≤ H/32) (discard : D' ≤ D + H/32)
    (chain : D₀ + ∑ i ∈ s, w i * d i = D')
    (loss : M * H ≤ L^2)
    (outside : (L - ∑ i ∈ s, w i * g i)^2 ≤ 4 * M * D₀)
    (inside : ∀ i ∈ s, (g i)^2 ≤ 4 * p * M * d i) :
    ∃ i ∈ s, d i ≤ D - H/32 := by
  let a := ∑ i ∈ s, w i * g i
  have mean : a^2 ≤ 4 * p * M * (D' - D₀) := by
    calc
      _ = ∑ i ∈ s, (2*a*(w i * g i) - a^2*w i) := by
        rw [sum_sub_distrib, ← mul_sum, ← mul_sum, total]
        change a^2 = 2*a*a-a^2*1
        ring
      _ ≤ ∑ i ∈ s, (4*p*M)*(w i*d i) := by
        refine sum_le_sum fun i hi => ?_
        have h := mul_le_mul_of_nonneg_left (inside i hi) (weights i hi).le
        have q := mul_nonneg (weights i hi).le (sq_nonneg (a - g i))
        linarith
      _ = _ := by rw [← mul_sum, show (∑ i ∈ s, w i * d i) = D' - D₀ by linarith]
  have bound : a^2 ≤ M * H / 8 := by
    have h := mul_le_mul_of_nonneg_left budget hm.le
    linarith [mul_nonneg (mul_nonneg hp hm.le) hd]
  change (L - a)^2 ≤ _ at outside
  have paid : H / 16 ≤ D₀ := by
    apply le_of_mul_le_mul_left _ hm
    linarith [sq_nonneg (L - 2*a), sq_nonneg L]
  have exists_pos : s.Nonempty := by
    by_contra empty
    simp [not_nonempty_iff_eq_empty.mp empty] at total
  by_contra! fail
  have h := sum_lt_sum_of_nonempty exists_pos fun i hi =>
    mul_lt_mul_of_pos_left (fail i hi) (weights i hi)
  rw [← sum_mul, total] at h
  linarith

#print axioms paying_fiber

/-- Combined accounting over rounds. Each b i is the number of bits
fixed in the density step divided by this round's reference size. -/
theorem total_cost {D b : ℕ → ℝ} {price H : ℝ} (r : ℕ)
    (step : ∀ i < r, D (i+1) + price*b i + H/32 ≤ D i) :
    D r + price * (∑ i ∈ range r, b i) + (r:ℝ) * (H/32) ≤ D 0 := by
  induction r with
  | zero => simp
  | succ r ih =>
    have prev := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
    have next := step r (Nat.lt_succ_self r)
    rw [sum_range_succ, Nat.cast_succ]
    linarith

/-- A uniform bound across both fixed patterns and random thinning. -/
theorem preserve {b u : ℕ → ℝ} {η : ℝ} (r : ℕ)
    (rate : (r:ℝ)*η ≤ 1/128) (spent : ∑ i ∈ range (r+1), b i ≤ 1/64)
    (start : u 0 = 1/8)
    (step : ∀ i < r, u (i+1) = (1-η)*(u i - b i))
    (sizes : ∀ i < r, u i - b i ≤ 1) (pos : 0 ≤ η) :
    1/16 < u r - b r := by
  have h : ∀ i ∈ range r, u i - u (i+1) ≤ b i + η := by
    intro i hi
    have lt := mem_range.mp hi
    rw [step i lt]
    linarith [mul_le_mul_of_nonneg_left (sizes i lt) pos]
  have hsum := sum_le_sum h
  rw [sum_range_sub', sum_add_distrib, sum_const, card_range, nsmul_eq_mul] at hsum
  rw [sum_range_succ] at spent
  linarith

#print axioms total_cost
#print axioms preserve
end NativePivots
