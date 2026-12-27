import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! A binary observation under a fixed conditional law. The two posterior
means are allowed to be arbitrary on null branches. Finite distributions
below can incorporate the choice of a fresh horizontal offset. -/

namespace Horizontal
open Finset Real
noncomputable section

structure Split where
  p : ℝ
  lo : 0 ≤ p
  hi : p ≤ 1
  b0 : ℝ
  b1 : ℝ

namespace Split

def mean (s : Split) := (1-s.p)*s.b0 + s.p*s.b1
def cov (s : Split) := s.p*s.b1 - s.mean*s.p
def shift (s : Split) :=
  (1-s.p)*|s.b0 - s.mean| + s.p*|s.b1 - s.mean|
def gain (s : Split) :=
  (1-s.p)*s.b0^2 + s.p*s.b1^2 - s.mean^2

/-- Exact conditional identity (9), including both deterministic bits. -/
theorem shift_eq (s : Split) : s.shift = 2 * |s.cov| := by
  have h₀ : (1-s.p)*(s.b0 - s.mean) = -s.cov := by
    unfold cov mean
    ring
  have h₁ : s.p*(s.b1 - s.mean) = s.cov := by
    unfold cov
    ring
  have l := congrArg abs h₀
  have r := congrArg abs h₁
  rw [abs_mul, abs_of_nonneg (sub_nonneg.mpr s.hi), abs_neg] at l
  rw [abs_mul, abs_of_nonneg s.lo] at r
  unfold shift
  rw [l, r, two_mul]

/-- The variance improvement is at least four times squared covariance. -/
theorem gain_bound (s : Split) : (2*|s.cov|)^2 ≤ s.gain := by
  rw [mul_pow, sq_abs]
  have id : s.gain - 2^2*s.cov^2 =
      s.p*(1-s.p)*((2*s.p-1)*(s.b1-s.b0))^2 := by
    unfold gain cov mean
    ring
  apply sub_nonneg.mp
  rw [id]
  exact mul_nonneg (mul_nonneg s.lo (sub_nonneg.mpr s.hi)) (sq_nonneg _)

end Split

variable {Ω : Type*} [Fintype Ω]

/-- One step of (8), averaged over conditioning histories and fresh indices. -/
theorem history (μ : Ω → ℝ) (s : Ω → Split)
    (hμ : ∀ x, 0 ≤ μ x) (mass : ∑ x, μ x = 1) :
    (∑ x, μ x * (2*|(s x).cov|))^2 ≤ ∑ x, μ x * (s x).gain := by
  let a := fun x => √(μ x)
  let b := fun x => √(μ x)*(2*|(s x).cov|)
  have rep : ∑ x, μ x * (2*|(s x).cov|) = ∑ x, a x * b x := by
    refine sum_congr rfl fun x _ => ?_
    dsimp [a, b]
    rw [← mul_assoc (√(μ x)), mul_self_sqrt (hμ x)]
  have ma : ∑ x, a x ^ 2 = 1 := by simpa only [a, sq_sqrt (hμ _)] using mass
  rw [rep]
  apply (sum_mul_sq_le_sq_mul_sq univ a b).trans
  rw [ma, one_mul]
  refine sum_le_sum fun x _ => ?_
  dsimp [b]
  rw [mul_pow, sq_sqrt (hμ x)]
  exact mul_le_mul_of_nonneg_left (s x).gain_bound (hμ x)

/-- Sum along random prefixes. The potential is the second moment of
the current prediction. The identity for its increment is an input. -/
theorem prefixes (μ : ℕ → Ω → ℝ) (s : ℕ → Ω → Split)
    (hμ : ∀ t x, 0 ≤ μ t x) (mass : ∀ t, ∑ x, μ t x = 1)
    (v : ℕ → ℝ) (v0 : 0 ≤ v 0) (m : ℕ) (vm : v m ≤ 1)
    (step : ∀ t, ∑ x, μ t x * (s t x).gain = v (t+1) - v t) :
    (∑ t ∈ range m, ∑ x, μ t x * (2*|(s t x).cov|))^2 ≤ (m : ℝ) := by
  let f := fun t => ∑ x, μ t x * (2*|(s t x).cov|)
  have budget : ∑ t ∈ range m, f t ^ 2 ≤ 1 := by
    calc
      _ ≤ ∑ t ∈ range m, (v (t+1) - v t) := by
        refine sum_le_sum fun t _ => ?_
        rw [← step]
        exact history _ _ (hμ t) (mass t)
      _ ≤ 1 := by rw [sum_range_sub]; linarith
  have h := sum_mul_sq_le_sq_mul_sq (range m) (fun _ => (1:ℝ)) f
  simp only [one_mul, one_pow, sum_const, card_range, nsmul_eq_mul, mul_one] at h
  exact h.trans (mul_le_of_le_one_right (by positivity) budget)



/-- (10) for any fixed prefix length k ≤ m. Here d measures the expected
absolute displacement of the vertical prediction from its initial value.
The step assumption is the triangle inequality and the covariance premise
is the global signed sampling bound with the preceding bits fixed. -/
theorem vertical (μ : ℕ → Ω → ℝ) (s : ℕ → Ω → Split)
    (d : ℕ → ℝ) (start : d 0 = 0)
    (T : ℝ) (k m : ℕ) (hkm : k ≤ m)
    (move : ∀ t, d (t+1) - d t ≤ ∑ x, μ t x * (s t x).shift)
    (sample : ∀ t, ∑ x, μ t x * |(s t x).cov| ≤ 2 / √T) :
    d k ≤ 4 * m / √T := by
  have single (t : ℕ) : d (t+1) - d t ≤ 4 / √T := by
    apply (move t).trans
    simp_rw [Split.shift_eq, mul_left_comm (μ t _) 2 _, ← mul_sum]
    exact (mul_le_mul_of_nonneg_left (sample t) (by norm_num : (0:ℝ) ≤ 2)).trans_eq
      (by ring)
  have h := sum_le_sum (s := range k) (fun t _ => single t)
  rw [sum_range_sub, start, sub_zero, sum_const, card_range, nsmul_eq_mul] at h
  apply h.trans
  rw [← mul_div_assoc, mul_comm (k : ℝ)]
  exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (by exact_mod_cast hkm)
    (by norm_num)) (sqrt_nonneg _)

/-- At a row j counts the horizontals. a is twice the vertical credit.
The result is twice the list weight. -/
def weight (j a e : ℕ) : ℕ :=
  if j = 3 ∧ a = 2 ∧ e = 0 then 4
  else if j ≥ 2 ∧ a > 0 then 3
  else if j+a = 0 then 0 else 2

theorem point (j a e : ℕ) (hj : j ≤ 3) (ha : a ≤ 2) :
    j + a ≤ 1 + weight j a e + 2*e := by
  unfold weight
  split_ifs <;> omega

/-- The coefficient in (2) after averaging. e bounds the expected
exception fraction and b bounds the four coverage errors separately. -/
theorem charge (j a w e b θ : ℝ)
    (hh : 3*(2/3-b) ≤ j) (hv : 2/3-θ/2-b ≤ a)
    (rows : j+2*a ≤ 1+2*(w+e)) :
    7/6-θ/2-(5/2)*b-e ≤ w := by linarith

#print axioms Split.shift_eq
#print axioms Split.gain_bound
#print axioms history
#print axioms prefixes
#print axioms vertical
#print axioms point
#print axioms charge

end
end Horizontal
