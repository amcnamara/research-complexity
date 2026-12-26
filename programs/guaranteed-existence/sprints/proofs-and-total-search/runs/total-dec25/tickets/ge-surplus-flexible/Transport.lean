import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Parts of the shifted measure proof. All statements are finite or exact.
The uniform estimates and their application to refinements are hand arguments. -/

noncomputable section
namespace Flexible
open Finset MeasureTheory Real

section Product
variable {I : Type} [DecidableEq I] (f : I → ℝ → ℝ) (j : I) (k : ℝ)
    (hf : ∀ i x, HasDerivAt (f i) ((if i = j then 1 else 0) - k) x)

def G (S : Finset I) (x : ℝ) := ∏ i ∈ S, f i x
def omissions (S : Finset I) (x : ℝ) := ∑ i ∈ S, G f (S.erase i) x
def twice (S : Finset I) (x : ℝ) := ∑ i ∈ S, omissions f (S.erase i) x

include hf

/-- The same pin j has derivative 1-k and all other slots have derivative -k. -/
lemma one (S : Finset I) (x : ℝ) :
    HasDerivAt (G f S)
      ((if j ∈ S then G f (S.erase j) x else 0) - k * omissions f S x) x := by
  have h := HasDerivAt.finset_prod (u := S) (f := f)
    (f' := fun i => (if i = j then 1 else 0) - k)
    (fun i _ => hf i x)
  simp only [smul_eq_mul, mul_sub, mul_ite, mul_one, mul_zero, sum_sub_distrib,
    sum_ite_eq', ← sum_mul] at h
  unfold omissions G
  rw [mul_comm k]
  exact h

lemma omitted (S : Finset I) (hj : j ∈ S) (x : ℝ) :
    HasDerivAt (omissions f S) (omissions f (S.erase j) x - k * twice f S x) x := by
  have h := HasDerivAt.sum (u := S)
    (A := fun i => G f (S.erase i))
    (A' := fun i => (if j ∈ S.erase i then G f ((S.erase i).erase j) x else 0) -
      k * omissions f (S.erase i) x) (fun i _ => one f j k hf (S.erase i) x)
  rw [sum_sub_distrib, ← mul_sum] at h
  have e : (∑ i ∈ S, if j ∈ S.erase i then G f ((S.erase i).erase j) x else 0)
      = omissions f (S.erase j) x := by
    simp only [mem_erase, hj, and_true, ne_eq]
    rw [← sum_filter]
    have hs : S.filter (fun i => ¬j = i) = S.erase j := by ext; simp [and_comm, ne_comm]
    rw [hs]
    unfold omissions
    exact sum_congr rfl fun i _ => by rw [erase_right_comm]
  rw [e] at h
  exact h

/-- Product Hessian in (5), before polarization. The double sum is ordered. -/
theorem hessian (S : Finset I) (hj : j ∈ S)
    (M M' M'' : ℝ → ℝ) (hM : ∀ x, HasDerivAt M (M' x) x)
    (hM' : ∀ x, HasDerivAt M' (M'' x) x) (x : ℝ) :
    deriv (deriv (fun y => M y * G f S y)) x =
      M'' x * G f S x + 2 * M' x * (G f (S.erase j) x - k * omissions f S x) +
      M x * (-2*k * omissions f (S.erase j) x + k^2 * twice f S x) := by
  have h (y : ℝ) := one f j k hf S y
  simp only [if_pos hj] at h
  have h' : deriv (fun y => M y * G f S y) =
      fun y => M' y * G f S y + M y * (G f (S.erase j) y - k * omissions f S y) :=
    funext fun y => ((hM y).mul (h y)).deriv
  have h0 := one f j k hf (S.erase j) x
  rw [if_neg (by simp : j ∉ S.erase j)] at h0
  have h1 := h0.sub ((omitted f j k hf S hj x).const_mul k)
  rw [h', (((hM' x).mul (h x)).add ((hM x).mul h1)).deriv]
  ring

end Product

#print axioms hessian

/-- Weighted integration with a uniform bound on the error in (6).
The endpoint can be on either side of zero. -/
theorem transport (l a E : ℝ) (B B' T : ℝ → ℝ)
    (hB : ∀ x, HasDerivAt B (B' x) x)
    (hT : IntervalIntegrable (fun x => exp (-l*x) * T x) volume 0 a)
    (hI : IntervalIntegrable (fun x => exp (-l*x) * (l * B x - B' x)) volume 0 a)
    (h : ∀ x ∈ Set.uIoc 0 a, |exp (-l*x) * (T x - (l*B x - B' x))| ≤ E) :
    |B 0 - (∫ x in (0:ℝ)..a, exp (-l*x) * T x) - exp (-l*a) * B a| ≤ E * |a| := by
  have hd (x : ℝ) :
      HasDerivAt (fun y => -(exp (-l*y) * B y)) (exp (-l*x) * (l * B x - B' x)) x := by
    convert ((((hasDerivAt_id' x).const_mul (-l)).exp).mul (hB x)).neg using 1
    ring
  have hint := intervalIntegral.integral_eq_sub_of_hasDerivAt (fun x _ => hd x) hI
  have hh := intervalIntegral.norm_integral_le_of_norm_le_const
    (a := 0) (b := a) (C := E)
    (f := fun x => exp (-l*x) * T x - exp (-l*x) * (l*B x - B' x))
    (fun x hx => by simpa only [Real.norm_eq_abs, ← mul_sub] using h x hx)
  rw [intervalIntegral.integral_sub hT hI, hint, Real.norm_eq_abs] at hh
  simp only [mul_zero, exp_zero, one_mul, sub_zero] at hh
  rw [← abs_neg]
  convert hh using 2
  ring

/-- The sharp Gaussian average (8), with the normalizing denominator. -/
theorem endpoint (b : ℝ) :
    (∫ z : ℝ, exp (-z^2/6) * exp (-3*b^2/2 + 2*b*z - z^2/2)) / √(6*π) =
      1 / 2 := by
  have hf : (fun z : ℝ => exp (-z^2/6) * exp (-3*b^2/2 + 2*b*z - z^2/2)) =
      (fun z : ℝ => exp (-(2/3) * (z - 3*b/2)^2)) := by
    funext z
    rw [← exp_add]
    congr 1
    ring
  rw [hf, integral_sub_right_eq_self (fun z : ℝ => exp (-(2/3) * z^2)) (3*b/2),
    integral_gaussian, ← Real.sqrt_div (by positivity)]
  rw [show π / (2/3) / (6*π) = 1/2 ^ 2 by field_simp; ring,
      show (1:ℝ)/2^2 = (1/2)^2 by norm_num, sqrt_sq (by norm_num)]

/-- The exponent on the entire interior segment in (12). -/
theorem intermediate (l u y c : ℝ) (hu : 0 ≤ u) (hl : u ≤ l) (hc : c ≤ 1) :
    (u-l)^2/2 - (y-l)^2/2 - (y-u*c)^2 ≤ (u-l)^2/6 := by
  have huc : u*c ≤ u := by nlinarith
  have h : (l-u)^2 ≤ (l-u*c)^2 := by nlinarith
  nlinarith only [h, sq_nonneg (3*y-l-2*u*c)]

#print axioms transport
#print axioms endpoint
#print axioms intermediate

end Flexible
