import Mathlib.Data.Real.Sqrt
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Finite steps of the two-read converse. All weights are real.
The probability space for the sampling estimate can include the stopping index. -/

namespace TwoReads
open Finset Real
noncomputable section

variable {Ω J : Type*} [Fintype Ω] [Fintype J]

def avg (μ f : Ω → ℝ) : ℝ := ∑ x, μ x * f x

/-- An inclusion weight for each member of a family. Each row of its
second moment matrix has sum at most three times the family size. -/
theorem sampled_second_moment (μ : Ω → ℝ) (hμ : ∀ x, 0 ≤ μ x)
    (r f : J → Ω → ℝ) (hr : ∀ j x, 0 ≤ r j x)
    (hf : ∀ j x, |f j x| ≤ 1)
    (joint : ∀ j, ∑ k, avg μ (fun x => r j x * r k x) ≤ 3 * (Fintype.card J : ℝ)) :
    avg μ (fun x => (∑ j, f j x * r j x)^2) ≤ 3 * (Fintype.card J : ℝ)^2 := by
  have point (x : Ω) : |∑ j, f j x * r j x| ≤ ∑ j, r j x := by
    apply (abs_sum_le_sum_abs _ _).trans
    refine sum_le_sum fun j _ => ?_
    rw [abs_mul, abs_of_nonneg (hr j x)]
    exact (mul_le_mul_of_nonneg_right (hf j x) (hr j x)).trans_eq (one_mul _)
  calc
    _ ≤ avg μ (fun x => (∑ j, r j x)^2) := by
      refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hμ x)
      simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) (point x) 2
    _ = ∑ j, ∑ k, avg μ (fun x => r j x * r k x) := by
      unfold avg
      simp only [sq, sum_mul, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun j _ => ?_
      rw [sum_comm]
      exact sum_congr rfl fun k _ => sum_congr rfl fun x _ => by ring
    _ ≤ ∑ _j : J, 3 * (Fintype.card J : ℝ) := sum_le_sum fun j _ => joint j
    _ = _ := by simp only [sum_const, card_univ, nsmul_eq_mul]; ring

/-- Signed covariance averages equal a product with the prediction
increment. State the unbiasedness and measurability identities separately.
The sum in W is unnormalized, as in sampled_second_moment. -/
theorem covariance_cost (μ : Ω → ℝ) (hμ : ∀ x, 0 ≤ μ x)
    (g before after W : Ω → ℝ) (cost n T : ℝ) (hn : 0 < n) (ht : 0 < T)
    (sample : n * cost = avg μ (fun x => (g x - before x) * W x))
    (observed : avg μ (fun x => (g x - after x) * W x) = 0)
    (moment : avg μ (fun x => W x ^ 2) ≤ 3 * n^2)
    (energy : avg μ (fun x => (after x - before x)^2) ≤ 1 / T) :
    cost^2 ≤ 3 / T := by
  let a := fun x => √(μ x) * (after x - before x)
  let b := fun x => √(μ x) * W x
  have rep : n * cost = ∑ x, a x * b x := by
    rw [sample, ← sub_zero (avg μ _), ← observed]
    unfold avg
    rw [← sum_sub_distrib]
    refine sum_congr rfl fun x _ => ?_
    dsimp [a,b]
    nlinarith only [congrArg (fun r : ℝ => r * ((after x - before x) * W x))
      (sq_sqrt (hμ x))]
  have ha : ∑ x, a x ^ 2 ≤ 1 / T := by
    simpa only [a, mul_pow, sq_sqrt (hμ _), avg] using energy
  have hb : ∑ x, b x ^ 2 ≤ 3 * n^2 := by
    simpa only [b, mul_pow, sq_sqrt (hμ _), avg] using moment
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hn)
  rw [← mul_pow, rep]
  refine (sum_mul_sq_le_sq_mul_sq univ a b).trans ?_
  calc
    _ ≤ 1/T * (3*n^2) := mul_le_mul ha hb (sum_nonneg fun _ _ => sq_nonneg _) (by positivity)
    _ = _ := by ring



/-- Uniform stopping controls the average squared increment if each
conditional update is orthogonal to the old predictor. -/
theorem telescope (μ : Ω → ℝ) (hμ : ∀ x, 0 ≤ μ x) (mass : ∑ x, μ x = 1)
    (a : ℕ → Ω → ℝ) (T : ℕ)
    (bounded : ∀ x, |a T x| ≤ 1)
    (orth : ∀ t, avg μ (fun x => (a (t+1) x - a t x) * a t x) = 0) :
    ∑ t ∈ range T, avg μ (fun x => (a (t+1) x - a t x)^2) ≤ 1 := by
  let v := fun t => avg μ (fun x => a t x ^ 2)
  have step (t : ℕ) :
      avg μ (fun x => (a (t+1) x - a t x)^2) = v (t+1) - v t := by
    rw [← sub_zero (v (t+1) - v t), ← mul_zero (2:ℝ), ← orth t]
    dsimp [v, avg]
    rw [mul_sum, ← sum_sub_distrib, ← sum_sub_distrib]
    exact sum_congr rfl fun _ _ => by ring
  simp_rw [step]
  rw [sum_range_sub]
  have low : 0 ≤ v 0 := sum_nonneg fun x _ => mul_nonneg (hμ x) (sq_nonneg _)
  apply (sub_le_self _ low).trans
  calc
    v T ≤ ∑ x, μ x := by
      refine sum_le_sum fun x _ => mul_le_of_le_one_right (hμ x) ?_
      simpa only [sq_abs, one_pow] using pow_le_pow_left₀ (abs_nonneg _) (bounded x) 2
    _ = 1 := mass

/-- The pointwise conditioned part of (8). The input squared inequality
is Cauchy-Schwarz on the vertical and the product of the two other indicators. -/
theorem three_lists (v v' f g c r : ℝ) (hv : 0 ≤ v) (hv1 : v ≤ 1)
    (hf : 0 ≤ f) (hg : 0 ≤ g) (hc : 0 ≤ c) (hc1 : c ≤ 1)
    (cs : r^2 ≤ v' * c) :
    r ≤ √v * √(f*g) + √|v'-v| + √|c-f*g| := by
  have dev : r^2 ≤ v*(f*g) + |v'-v| + |c-f*g| := by
    have d₁ := mul_le_mul_of_nonneg_right (le_abs_self (v'-v)) hc
    have d₂ := mul_le_of_le_one_right (abs_nonneg (v'-v)) hc1
    have d₃ := mul_le_mul_of_nonneg_left (le_abs_self (c-f*g)) hv
    have d₄ := mul_le_of_le_one_left (abs_nonneg (c-f*g)) hv1
    linarith
  have sr (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) : √(x+y) ≤ √x + √y := by
    exact sqrt_le_iff.mpr ⟨by positivity, by
      nlinarith [sq_sqrt hx, sq_sqrt hy, mul_nonneg (sqrt_nonneg x) (sqrt_nonneg y)]⟩
  calc
    r ≤ |r| := le_abs_self _
    _ = √(r^2) := (sqrt_sq_eq_abs r).symm
    _ ≤ _ := (sqrt_le_sqrt dev).trans <| by
      apply (sr _ _ (by positivity) (by positivity)).trans
      refine add_le_add ?_ le_rfl
      rw [← sqrt_mul hv]
      exact sr _ _ (by positivity) (by positivity)

/-- Cauchy on the two conditional means over the extra layer observation. -/
theorem mean_geometric (μ f g : Ω → ℝ) (hμ : ∀ x, 0 ≤ μ x)
    (hf : ∀ x, 0 ≤ f x) (hg : ∀ x, 0 ≤ g x) :
    avg μ (fun x => √(f x * g x)) ≤ √(avg μ f * avg μ g) := by
  rw [sqrt_mul (show 0 ≤ avg μ f from sum_nonneg fun x _ => mul_nonneg (hμ x) (hf x))]
  apply le_of_eq_of_le _ (sum_sqrt_mul_sqrt_le univ
    (fun x => mul_nonneg (hμ x) (hf x)) (fun x => mul_nonneg (hμ x) (hg x)))
  refine sum_congr rfl fun x _ => ?_
  dsimp only
  rw [sqrt_mul (hf x), sqrt_mul (hμ x), sqrt_mul (hμ x)]
  nlinarith only [congrArg (fun r : ℝ => r * (√(f x) * √(g x))) (sq_sqrt (hμ x))]

/-- Entropy cost on the support of the observed letter law, in nats.
Here z is the reference mass times the success probability to power 1/w.
The reference sum Z may also include letters outside the support. -/
theorem support_charge (α z : J → ℝ) (hα : ∀ j, 0 < α j)
    (hz : ∀ j, 0 < z j) (prob : ∑ j, α j = 1)
    (d Z w : ℝ) (hd : 0 < d) (hzsum : ∑ j, z j ≤ Z)
    (hw : 0 ≤ w) (hw2 : w ≤ 2) :
    w * (-log d) - 2 * max (Z-d) 0 / d ≤
      w * ∑ j, α j * log (α j / z j) := by
  have per (j : J) :
      α j * (1 - log d) - z j / d ≤ α j * log (α j / z j) := by
    have h := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos (hz j) (mul_pos (hα j) hd))) (hα j).le
    rw [log_div (hz j).ne' (mul_pos (hα j) hd).ne', log_mul (hα j).ne' hd.ne',
      mul_sub (α j) (_ / _) _, mul_div_assoc', mul_div_mul_left _ _ (hα j).ne'] at h
    rw [log_div (hα j).ne' (hz j).ne']
    linarith
  have total := sum_le_sum (s := univ) (fun j _ => per j)
  have sm : ∑ j, z j / d = (∑ j, z j) / d := by simp only [div_eq_mul_inv, sum_mul]
  rw [sum_sub_distrib, ← sum_mul, prob, sm] at total
  apply le_trans _ (mul_le_mul_of_nonneg_left total hw)
  have e : w * (∑ j, z j - d) ≤ 2 * max (Z-d) 0 :=
    (mul_le_mul_of_nonneg_left
      ((sub_le_sub_right hzsum d).trans (le_max_left _ _)) hw).trans
      (mul_le_mul_of_nonneg_right hw2 (le_max_right _ _))
  field_simp
  exact div_le_div_of_nonneg_right (by linarith only [e]) hd.le

/-- A repeated frequent window can witness at most a quadratic number of
bad base points. The hypotheses are the frequency and pair counts in (2). -/
theorem missed (count : J → ℝ) (d eps delta bad : ℝ)
    (hd : 0 < d) (he : 0 ≤ eps) (hd' : 0 < delta)
    (lo : ∀ i, 0 ≤ count i) (cap : ∀ i, count i ≤ eps*d^2)
    (usage : ∑ i, count i ≤ 2*d^2)
    (pairs : bad*(delta*d)^2 ≤ 3 * ∑ i, count i ^ 2) :
    bad ≤ 6*eps*d^2/delta^2 := by
  have b : ∑ i, count i ^ 2 ≤ eps*d^2 * (2*d^2) := by
    apply le_trans _ (mul_le_mul_of_nonneg_left usage (by positivity))
    rw [mul_sum]
    exact sum_le_sum fun i _ => by rw [sq]; exact mul_le_mul_of_nonneg_right (cap i) (lo i)
  apply (le_div_iff₀ (by positivity)).2
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hd)
  linarith

/-- Four directions at a row, with j counted horizontal lines.
Weights are doubled for integer arithmetic. -/
def weight (j a e : ℕ) : ℕ :=
  if j = 3 ∧ a = 1 ∧ e = 0 then 4
  else if j = 2 ∧ a = 1 then 3
  else if j+a = 0 then 0 else 2

theorem point (j a e : ℕ) (hj : j ≤ 3) (ha : a ≤ 1) :
    j + 2*a ≤ 1 + weight j a e + 2*e := by
  unfold weight
  split_ifs <;> omega

#print axioms sampled_second_moment
#print axioms covariance_cost
#print axioms telescope
#print axioms three_lists
#print axioms mean_geometric
#print axioms support_charge
#print axioms missed
#print axioms point

end
end TwoReads
