import Mathlib.Data.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! An alternative, one-endpoint-at-a-time estimate. Logarithms are natural.
    The zero cases use the total real log, always multiplied by zero. -/

namespace RepairCheck
open Real

private noncomputable def error (x : ℝ) :=
  x * log x - x + 1 - (x-1)^2 / 3

private noncomputable def slopeAt (x : ℝ) :=
  log x - 2*(x-1)/3

private theorem diff {x : ℝ} (hx : 0 < x) : HasDerivAt error (slopeAt x) x := by
  have hi := hasDerivAt_id' x
  have h := ((((hi.mul (Real.hasDerivAt_log hx.ne')).sub hi).add_const 1).sub
    (((hi.sub_const 1).pow 2).div_const 3))
  unfold error slopeAt
  convert h using 1
  field_simp

/-- A lower bound on the entropy integrand on the exact interval needed below. -/
theorem tangent {x : ℝ} (hx : 0 ≤ x) (ht : x ≤ 3/2) :
    (x-1)^2 / 3 ≤ x * log x - x + 1 := by
  rcases hx.eq_or_lt with e | hp
  · subst x
    norm_num
  have one : error 1 = 0 := by simp [error]
  suffices h : 0 ≤ error x by
    exact sub_nonneg.mp h
  rcases lt_trichotomy x 1 with lt | eq | gt
  · obtain ⟨u, ⟨hu, hu'⟩, h⟩ := exists_hasDerivAt_eq_slope error slopeAt lt
      (fun y hy => (diff (hp.trans_le hy.1)).continuousAt.continuousWithinAt)
      (fun y hy => diff (hp.trans hy.1))
    have le : slopeAt u ≤ 0 := by
      unfold slopeAt
      linarith only [log_le_sub_one_of_pos (hp.trans hu), hu']
    have hm := mul_nonpos_of_nonpos_of_nonneg le (sub_nonneg.mpr lt.le)
    rw [eq_div_iff (sub_ne_zero.mpr lt.ne')] at h
    linarith only [one, hm, h]
  · rw [eq, one]
  · obtain ⟨u, ⟨hu, hu'⟩, h⟩ := exists_hasDerivAt_eq_slope error slopeAt gt
      (fun y hy => (diff (zero_lt_one.trans_le hy.1)).continuousAt.continuousWithinAt)
      (fun y hy => diff (zero_lt_one.trans hy.1))
    have pos := zero_lt_one.trans hu
    have lb := log_le_sub_one_of_pos (inv_pos.mpr pos)
    rw [log_inv] at lb
    have le : 0 ≤ slopeAt u := by
      unfold slopeAt
      apply nonneg_of_mul_nonneg_left _ pos
      have m := mul_le_mul_of_nonneg_right lb pos.le
      have mm := mul_nonneg (sub_nonneg.mpr hu.le) (sub_nonneg.mpr (hu'.le.trans ht))
      rw [sub_mul, inv_mul_cancel₀ pos.ne'] at m
      linarith only [m, mm]
    have hm := mul_nonneg le (sub_nonneg.mpr gt.le)
    rw [eq_div_iff (sub_ne_zero.mpr gt.ne')] at h
    linarith only [one, hm, h]

private theorem scaled {a : ℝ} (ha : 0 ≤ a) (ht : a ≤ 3/2) :
    6*a^2 - 6*a + 2*a*(a-1)^2 ≤ 3*a^2*log (a^2) := by
  rw [log_pow]
  norm_num
  linarith only [mul_le_mul_of_nonneg_left (tangent ha ht) ha]

theorem normalized {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (s : a^2 + b^2 = 2) :
    2*(a-b)^2 ≤ 3*(a^2*log (a^2) + b^2*log (b^2)) := by
  have ax : a ≤ 3/2 := by nlinarith [sq_nonneg b]
  have bx : b ≤ 3/2 := by nlinarith [sq_nonneg a]
  have ab : 0 ≤ 2-a-b := by nlinarith [sq_nonneg (a-b)]
  linarith only [scaled ha ax, scaled hb bx, mul_nonneg (mul_nonneg ha hb) ab,
    congrArg (fun t : ℝ => (a+b)*t) s]

noncomputable def js (p q : ℝ) : ℝ :=
  (p*log (p/((p+q)/2)) + q*log (q/((p+q)/2)))/2

/-- Jensen-Shannon dominates two thirds of squared Hellinger, term by term. -/
theorem jsLower {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) :
    (√p - √q)^2 ≤ 3*js p q := by
  rcases (add_nonneg hp hq).eq_or_lt with e | pos
  · have p0 : p = 0 := by linarith
    have q0 : q = 0 := by linarith
    simp [js, p0, q0]
  let u := (p+q)/2
  have hu : 0 < u := by unfold u; positivity
  have eq (z : ℝ) (hz : 0 ≤ z) : (√z/√u)^2 = z/u := by
    rw [div_pow, sq_sqrt hz, sq_sqrt hu.le]
  have norm : (√p/√u)^2 + (√q/√u)^2 = 2 := by
    rw [eq p hp, eq q hq, ← add_div, div_eq_iff hu.ne']
    unfold u
    ring
  have h := normalized (div_nonneg (sqrt_nonneg _) (sqrt_nonneg _))
    (div_nonneg (sqrt_nonneg _) (sqrt_nonneg _)) norm
  rw [eq p hp, eq q hq, ← sub_div, div_pow, sq_sqrt hu.le] at h
  unfold js
  change _ ≤ 3*((p*log (p/u) + q*log (q/u))/2)
  field_simp [hu.ne'] at h
  linarith only [(div_le_div_iff_of_pos_right hu).mp h]

private theorem rootMove {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) :
    (√p - √q)^2 ≤ |p-q| := by
  rcases le_total (√p) (√q) with le | le
  · linarith only [neg_le_abs (p-q), sq_sqrt hp, sq_sqrt hq,
      mul_le_mul_of_nonneg_left le (sqrt_nonneg p)]
  · linarith only [le_abs_self (p-q), sq_sqrt hp, sq_sqrt hq,
      mul_le_mul_of_nonneg_left le (sqrt_nonneg q)]

private theorem path (x a b c z : ℝ) :
    3*(x-z)^2 ≤ 8*((a-b)^2 + (b-c)^2) + 24*((x-a)^2 + (c-z)^2) := by
  linarith only [sq_nonneg (3*((x-a)+(c-z))-(a-c)),
    sq_nonneg ((a-b)-(b-c)), sq_nonneg ((x-a)-(c-z))]

/-- A single slot. p,a,c belong to the centre at 00,10,01. The four
    endpoint entries satisfy the rectangle identity after averaging. -/
theorem slot {p a c u x z v : ℝ}
    (hp : 0 ≤ p) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (hu : 0 ≤ u) (hx : 0 ≤ x) (hz : 0 ≤ z) (hv : 0 ≤ v)
    (rect : x*z = u*v) :
    x+z-u-v ≤ 8*(js a p + js p c) + 8*(|x-a| + |c-z|) := by
  have pasted : √x * √z = √u * √v := by
    rw [← sqrt_mul hx, ← sqrt_mul hu, rect]
  have gap : x+z-u-v ≤ (√x-√z)^2 := by
    linarith only [sq_nonneg (√u-√v), pasted,
      sq_sqrt hx, sq_sqrt hz, sq_sqrt hu, sq_sqrt hv]
  linarith only [gap, path (√x) (√a) (√p) (√c) (√z), jsLower ha hp, jsLower hp hc,
    rootMove hx ha, rootMove hc hz]

/-- No stochastic hypothesis on the 11 vector apart from its deficit.
    The only normalization used here concerns the other endpoint vectors. -/
theorem corners {ι : Type*} [Fintype ι] (p a c u x z v : ι → ℝ) (deficit : ℝ)
    (hp : ∀ i, 0 ≤ p i) (ha : ∀ i, 0 ≤ a i) (hc : ∀ i, 0 ≤ c i)
    (hu : ∀ i, 0 ≤ u i) (hx : ∀ i, 0 ≤ x i) (hz : ∀ i, 0 ≤ z i)
    (hv : ∀ i, 0 ≤ v i) (rect : ∀ i, x i*z i = u i*v i)
    (h00 : ∑ i, u i = 1) (h10 : ∑ i, x i = 1) (h01 : ∑ i, z i = 1)
    (h11 : ∑ i, v i = 1-deficit) :
    deficit/4 ≤ 4*((∑ i, (js (a i) (p i) + js (p i) (c i)))/2) +
      4*((∑ i, (|x i-a i| + |c i-z i|))/2) := by
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    slot (hp i) (ha i) (hc i) (hu i) (hx i) (hz i) (hv i) (rect i)
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    h00, h01, h10, h11] at h
  simp only [Finset.sum_add_distrib]
  linarith only [h]

/-- The direct averaged bound plus the trivial quarter imply the requested
    tuning inequality, even with a real tuning parameter. -/
theorem tuning {B k t L d : ℝ} (width : 2 ≤ B) (ht : 0 < t)
    (hk : t ≤ k) (motion : 0 ≤ d) (trivialBound : L ≤ 1/4)
    (direct : L ≤ 4*log B/k + 16*d) :
    L ≤ 4*log (B+1)/t + t*d := by
  have large : 1 ≤ log (B+1) :=
    (le_log_iff_exp_le (by linarith)).mpr (by linarith [Real.exp_one_lt_d9])
  rcases le_total t 16 with small | big
  · have lb : 1/4 ≤ 4*log (B+1)/t := (le_div_iff₀ ht).mpr (by linarith)
    linarith only [lb, trivialBound, mul_nonneg ht.le motion]
  · have logStep : log B ≤ log (B+1) := log_le_log (by linarith) (by linarith)
    exact direct.trans (add_le_add
      (div_le_div₀ (by linarith) (by linarith only [logStep]) ht hk)
      (mul_le_mul_of_nonneg_right big motion))

#print axioms tuning

#print axioms slot
#print axioms corners

#print axioms tangent
#print axioms normalized
#print axioms jsLower
end RepairCheck
