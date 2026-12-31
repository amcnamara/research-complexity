import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Local estimate for conditional entropy deficits of products. All logs are natural. -/
namespace DisjointCover
open Real
noncomputable section

/-- Twice the mass-weighted Jensen–Shannon summand. -/
def J (a b : ℝ) : ℝ :=
  a * log a + b * log b - (a+b) * log ((a+b)/2)

private lemma growth (f f' : ℝ → ℝ) {b : ℝ} (hb : 0 ≤ b)
    (hc : ContinuousOn f (Set.Icc 0 b))
    (hd : ∀ x ∈ Set.Ioo 0 b, HasDerivAt f (f' x) x)
    (hp : ∀ x ∈ Set.Ioo 0 b, 0 ≤ f' x) : f 0 ≤ f b := by
  rcases hb.eq_or_lt with h | h
  · rw [h]
  obtain ⟨x, hx, e⟩ := exists_hasDerivAt_eq_slope f f' h hc hd
  rw [sub_zero, eq_div_iff h.ne'] at e
  exact sub_nonneg.mp (e ▸ (mul_nonneg (hp x hx) hb) : 0 ≤ f b - f 0)

private lemma exp_pade {y : ℝ} (hy : 0 ≤ y) (hu : y ≤ 1/2) :
    exp y ≤ (2+y)/(2-y) := by
  let f (x : ℝ) := 2+x-(2-x)*exp x
  let g (x : ℝ) := 1 - (1-x)*exp x
  have h := growth f g hy (by unfold f; fun_prop)
    (by
      intro x _
      have hi := hasDerivAt_id' x
      have d := (hi.const_add 2).sub ((hi.const_sub 2).mul (hasDerivAt_exp x))
      unfold f g
      convert d using 1
      ring)
    (by
      intro x _
      have e := mul_le_mul_of_nonneg_right (add_one_le_exp (-x)) (exp_pos x).le
      rw [← exp_add, neg_add_cancel, exp_zero] at e
      unfold g
      linarith)
  rw [le_div_iff₀ (by linarith : 0 < 2-y)]
  simp only [f, exp_zero] at h
  linarith

private lemma pos {y : ℝ} (hy : 0 ≤ y) (hu : y ≤ 1/2) : 0 < 2 - exp y := by
  have h := (exp_pade hy hu).trans_lt
    ((div_lt_iff₀ (by linarith : 0 < 2-y)).mpr (show 2+y < 2*(2-y) by linarith))
  exact sub_pos.mpr h

private def F (y : ℝ) :=
  (1-2*y)*log (1-2*y) - 2*((1-y)*log (1-y)) + y + log (2-exp y)

private def G (y : ℝ) :=
  2*(log (1-y)-log (1-2*y)) + 1 - exp y/(2-exp y)

private def H (y : ℝ) :=
  2/((1-2*y)*(1-y)) - 2*exp y/(2-exp y)^2

private lemma H_nonneg {y : ℝ} (hy : 0 ≤ y) (hu : y < 1/2) : 0 ≤ H y := by
  let v := (2+y)/(2-y)
  have hv : v < 2 := (div_lt_iff₀ (by linarith : 0 < 2-y)).mpr (by linarith)
  have hv' : exp y ≤ v := exp_pade hy hu.le
  have h1 : 0 < 1-2*y := by linarith
  have h2 : 0 < 1-y := by linarith
  have h3 : 0 < 2-y := by linarith
  have h4 := pos hy hu.le
  have ht : (1-2*y)*(1-y)*v ≤ (2-v)^2 := by
    unfold v
    field_simp
    rw [div_le_div_iff₀ h3 (sq_pos_of_pos h3), sq, ← mul_assoc, mul_le_mul_iff_of_pos_right h3]
    nlinarith only [mul_nonneg (sq_nonneg y)
      (show 0 ≤ 2-3*y+2*y^2 by nlinarith [sq_nonneg y])]
  have hq := (mul_le_mul_of_nonneg_left hv' (mul_pos h1 h2).le).trans ht
  have he : (2-v)^2 ≤ (2-exp y)^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hv') (show 0 ≤ 4-v-exp y by linarith)]
  unfold H
  rw [sub_nonneg, div_le_div_iff₀ (by positivity) (by positivity)]
  linarith only [hq.trans he]

private lemma diffG {x : ℝ} (hx : 0 ≤ x) (hu : x < 1/2) :
    HasDerivAt G (H x) x := by
  have h1 : 0 < 1-2*x := by linarith
  have h2 : 0 < 1-x := by linarith
  have h3 := pos hx hu.le
  have hi := hasDerivAt_id' x
  have de := hasDerivAt_exp x
  have d1 := (hi.const_sub 1).log h2.ne'
  have d2 := ((hi.const_mul 2).const_sub 1).log h1.ne'
  have d3 := de.div (de.const_sub 2) h3.ne'
  have d := (((d1.sub d2).const_mul 2).add_const 1).sub d3
  unfold G H
  convert d using 1
  field_simp
  ring

private lemma G_nonneg {y : ℝ} (hy : 0 ≤ y) (hu : y < 1/2) : 0 ≤ G y := by
  have h := growth G H hy
    (fun _ hx => (diffG hx.1 (hx.2.trans_lt hu)).continuousAt.continuousWithinAt)
    (fun _ hx => diffG hx.1.le (hx.2.trans hu))
    (fun _ hx => H_nonneg hx.1.le (hx.2.trans hu))
  rwa [show G 0 = 0 by norm_num [G]] at h

private lemma diffF {x : ℝ} (hx : 0 ≤ x) (hu : x < 1/2) :
    HasDerivAt F (G x) x := by
  have h1 : 0 < 1-2*x := by linarith
  have h2 : 0 < 1-x := by linarith
  have h3 := pos hx hu.le
  have hi := hasDerivAt_id' x
  have d1 := (hasDerivAt_mul_log h1.ne').comp x ((hi.const_mul 2).const_sub 1)
  have d2 := (hasDerivAt_mul_log h2.ne').comp x (hi.const_sub 1)
  have d3 := ((hasDerivAt_exp x).const_sub 2).log h3.ne'
  have d := ((d1.sub (d2.const_mul 2)).add hi).add d3
  unfold F G
  convert d using 1
  ring

private lemma F_nonneg {y : ℝ} (hy : 0 ≤ y) (hu : y ≤ 1/2) : 0 ≤ F y := by
  have hc : ContinuousOn F (Set.Icc 0 y) := by
    intro x hx
    have p := pos hx.1 (hx.2.trans hu)
    have h1 : Continuous (fun x : ℝ => (1-2*x)*log (1-2*x)) :=
      Real.continuous_mul_log.comp (by fun_prop : Continuous fun x : ℝ => 1-2*x)
    have h2 : Continuous (fun x : ℝ => (1-x)*log (1-x)) :=
      Real.continuous_mul_log.comp (by fun_prop : Continuous fun x : ℝ => 1-x)
    exact (((h1.sub (continuous_const.mul h2)).add continuous_id').continuousAt.add
      ((continuousAt_const.sub (Real.continuous_exp.continuousAt)).log p.ne')).continuousWithinAt
  have h := growth F G hy hc (fun _ hx => diffF hx.1.le (hx.2.trans_le hu))
    (fun _ hx => G_nonneg hx.1.le (hx.2.trans_le hu))
  rwa [show F 0 = 0 by norm_num [F]] at h

private lemma scalar_KL {x u : ℝ} (hx : 0 ≤ x) (hu : 0 < u) :
    x - u ≤ x * log x - x * log u := by
  rcases hx.eq_or_lt with h | h
  · rw [← h]
    simpa using hu.le
  have e := mul_le_mul_of_nonneg_right (log_le_sub_one_of_pos (div_pos hu h)) h.le
  rw [log_div hu.ne' h.ne', sub_mul (u/x), div_mul_cancel₀ _ h.ne'] at e
  linarith only [e]

/-- Binary log-sum inequality at a tilted reference pair. -/
private lemma tangent {a b y : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hy : 0 ≤ y) (hu : y ≤ 1/2) :
    a * log (2-exp y) + b*y ≤ J a b := by
  rcases (add_nonneg ha hb).eq_or_lt with e | e
  · have ea : a = 0 := by linarith
    have eb : b = 0 := by linarith
    simp [ea, eb, J]
  have p := pos hy hu
  have hm : 0 < (a+b)/2 := by positivity
  have x := scalar_KL ha (mul_pos hm p)
  have z := scalar_KL hb (mul_pos hm (exp_pos y))
  rw [log_mul hm.ne' p.ne'] at x
  rw [log_mul hm.ne' (exp_pos _).ne', log_exp] at z
  unfold J
  linarith only [x, z]

private lemma J_nonneg {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ J a b := by
  have e := tangent ha hb (le_refl 0) (by norm_num)
  norm_num at e
  exact e

private lemma mul_log_product (a c : ℝ) (ha : 0 < a) :
    a*c*log (a*c) = a*c*log a + a*(c*log c) := by
  rcases eq_or_ne c 0 with h | h
  · simp [h]
  rw [log_mul ha.ne' h]
  ring

private lemma at_small {a y : ℝ} (ha : 0 < a) (hy : 0 ≤ y) (hu : y ≤ 1/2) :
    -a*(y+log (2-exp y)) ≤ J a (a*(1-2*y)) := by
  have h := mul_nonneg ha.le (F_nonneg hy hu)
  have he : (a + a*(1-2*y))/2 = a*(1-y) := by ring
  have hn : 0 < 1-y := by linarith
  unfold J
  rw [mul_log_product _ _ ha, he, log_mul ha.ne' hn.ne']
  unfold F at h
  linarith only [h]

private lemma corner_ordered {a b c d : ℝ} (ha : 0 < a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (he : a*d = b*c) (h : c ≤ a) :
    (b+c-a-d)/2 ≤ J a b + J a c := by
  let y := (a-c)/(2*a)
  have hy : 0 ≤ y := div_nonneg (by linarith) (by positivity)
  have hu : y ≤ 1/2 := (div_le_iff₀ (by positivity : (0:ℝ) < 2*a)).mpr (by linarith)
  have ca : a*(1-2*y) = c := by
    unfold y
    field_simp
    ring
  have da : b*(1-2*y) = d := by
    apply mul_left_cancel₀ ha.ne'
    rw [he, mul_left_comm, ca]
  have h1 := at_small ha hy hu
  rw [ca] at h1
  linarith only [h1, ca, da, tangent ha.le hb hy hu]

/-- The entropy deficit at the two choices of selector pays half the
    mixed difference of a nonnegative product, including the zero cases. -/
theorem corner {a b c d : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hd : 0 ≤ d) (he : a*d = b*c) :
    (b+c-a-d)/2 ≤ J a b + J a c := by
  rcases ha.eq_or_lt with h | hp
  · rw [← h]
    have l := log_le_sub_one_of_pos (show (0:ℝ) < 2⁻¹ by norm_num)
    rw [log_inv] at l
    have h2 : (1:ℝ)/2 ≤ log 2 := by norm_num at l; linarith
    have hJ (z : ℝ) (hz : 0 ≤ z) : z/2 ≤ J 0 z := by
      rcases hz.eq_or_lt with e | e
      · simp [J, ← e]
      simp only [J, zero_mul, zero_add, log_div e.ne' (by norm_num : (2:ℝ) ≠ 0)]
      linarith only [mul_le_mul_of_nonneg_left h2 hz]
    linarith only [hJ b hb, hJ c hc, hd]
  rcases le_total c a with e | e
  · exact corner_ordered hp hb hc he e
  rcases le_total b a with f | f
  · rw [add_comm b c, add_comm (J a b)]
    exact corner_ordered hp hc hb (by rw [mul_comm c b, he]) f
  have h0 : b+c-a-d ≤ 0 := by
    apply nonpos_of_mul_nonpos_right _ hp
    linarith only [mul_nonneg (sub_nonneg.mpr e) (sub_nonneg.mpr f), he]
  linarith only [h0, J_nonneg ha hb, J_nonneg ha hc]


open Finset

/-- Sum the local estimates on products after fixing the other selectors.
    The input arrays are unnormalized masses, including the hypothetical hit. -/
theorem payment {ι : Type*} [Fintype ι] (a b c d : ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i) (hc : ∀ i, 0 ≤ c i)
    (hd : ∀ i, 0 ≤ d i) (he : ∀ i, a i * d i = b i * c i) :
    ((∑ i, b i) - (∑ i, d i) + (∑ i, c i) - (∑ i, a i))/8 ≤
      ∑ i, (J (a i) (b i) + J (a i) (c i))/4 := by
  have h := sum_le_sum (s := univ) (fun i _ =>
    corner (ha i) (hb i) (hc i) (hd i) (he i))
  simp only [div_eq_mul_inv, ← sum_mul, sum_sub_distrib, sum_add_distrib] at h ⊢
  linarith

/-- Optimize the row distribution in the relative-entropy bound.
    Only the reference weights on the retained rows are needed. -/
theorem price {ι : Type*} [Fintype ι] (p s : ι → ℝ) (r : ℝ)
    (hr : 0 < r) (hp : ∀ i, 0 < p i)
    (h : ∀ q : ι → ℝ, (∀ i, 0 ≤ q i) → (∑ i, q i) = 1 →
      (∑ i, q i * s i) ≤ log r + ∑ i, q i * log (q i / p i)) :
    (∑ i, p i * exp (s i)) ≤ r := by
  let Z := ∑ i, p i * exp (s i)
  change Z ≤ r
  by_cases hz : 0 < Z
  · let q := fun i => p i * exp (s i) / Z
    have hq (i : ι) : 0 ≤ q i :=
      (div_pos (mul_pos (hp i) (exp_pos _)) hz).le
    have hsum : ∑ i, q i = 1 := by
      unfold q
      simp only [div_eq_mul_inv, ← sum_mul]
      exact mul_inv_cancel₀ hz.ne'
    have hlog (i : ι) : log (q i / p i) = s i - log Z := by
      unfold q
      rw [log_div (div_pos (mul_pos (hp i) (exp_pos _)) hz).ne' (hp i).ne',
        log_div (mul_pos (hp i) (exp_pos _)).ne' hz.ne',
        log_mul (hp i).ne' (exp_pos _).ne', log_exp]
      ring
    have he := h q hq hsum
    simp only [hlog, mul_sub, sum_sub_distrib, ← sum_mul, hsum, one_mul] at he
    exact (log_le_log_iff hz hr).mp (by linarith)
  · exact (not_lt.mp hz).trans hr.le

#print axioms DisjointCover.corner
#print axioms DisjointCover.payment
#print axioms DisjointCover.price

end
end DisjointCover
