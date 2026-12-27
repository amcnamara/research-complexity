import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite lower bounds for ball and pair requests, with scalar inputs from
the permutation count, vertex expansion and the protocol union bound. -/
namespace CubeReports
noncomputable section
open Finset Real

def G (K x : ℝ) : ℝ := K*x / (1+(K-1)*x)

lemma den {K x : ℝ} (hk : 1 ≤ K) (hx : 0 ≤ x) :
    0 < 1+(K-1)*x := by
  linarith [mul_nonneg (sub_nonneg.mpr hk) hx]

lemma change_x {K x y : ℝ} (hk : 1 ≤ K) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    G K y - G K x = K * (y-x) / ((1+(K-1)*x)*(1+(K-1)*y)) := by
  unfold G
  field_simp [(den hk hx).ne', (den hk hy).ne']
  ring

lemma mono_x {K x y : ℝ} (hk : 1 ≤ K) (hx : 0 ≤ x) (h : x ≤ y) :
    G K x ≤ G K y := by
  have hy := hx.trans h
  rw [← sub_nonneg, change_x hk hx hy]
  exact div_nonneg (mul_nonneg (by linarith) (sub_nonneg.mpr h))
    (mul_pos (den hk hx) (den hk hy)).le

lemma mono_K {K J x : ℝ} (hk : 1 ≤ K) (hj : K ≤ J) (hx : 0 ≤ x) (h1 : x ≤ 1) :
    G K x ≤ G J x := by
  unfold G
  rw [div_le_div_iff₀ (den hk hx) (den (hk.trans hj) hx)]
  linarith only [mul_nonneg (mul_nonneg (sub_nonneg.mpr hj) hx) (sub_nonneg.mpr h1)]

lemma compose {K J x : ℝ} (hk : 1 ≤ K) (hj : 1 ≤ J) (hx : 0 ≤ x) :
    G K (G J x) = G (K*J) x := by
  have hjx := den hj hx
  have hkjx := den (one_le_mul_of_one_le_of_one_le hk hj) hx
  have hg : 0 ≤ G J x := div_nonneg (mul_nonneg (by linarith) hx) hjx.le
  apply (div_eq_iff (den hk hg).ne').mpr
  unfold G
  field_simp [hjx.ne', hkjx.ne']
  ring

lemma one_step {x s : ℝ} (hs : 0 ≤ s) (hx : 0 ≤ x) (h1 : x ≤ 1) :
    G (1+s) x ≤ x + s*x*(1-x) := by
  unfold G
  rw [div_le_iff₀ (den (show 1 ≤ 1+s by linarith) hx)]
  linarith only [mul_nonneg (sq_nonneg (s*x)) (sub_nonneg.mpr h1)]

/-- Closed neighborhood densities from any one-step expansion estimate. -/
theorem expand (a : ℕ → ℝ) (s : ℝ) (hs : 0 ≤ s)
    (lo : ∀ n, 0 ≤ a n) (hi : ∀ n, a n ≤ 1)
    (step : ∀ n, a n + s*a n*(1-a n) ≤ a (n+1)) (r : ℕ) :
    G ((1+s)^r) (a 0) ≤ a r := by
  have h : 1 ≤ 1+s := by linarith
  induction r with
  | zero => simp [G]
  | succ r ih =>
    have hr : 1 ≤ (1+s)^r := one_le_pow₀ h
    have hn : 0 ≤ G ((1+s)^r) (a 0) :=
      div_nonneg (mul_nonneg (by linarith) (lo 0)) (den hr (lo 0)).le
    rw [pow_succ', ← compose h hr (lo 0)]
    exact (mono_x h hn ih).trans ((one_step hs (lo r) (hi r)).trans (step r))

lemma error {K x y E : ℝ} (hk : 1 ≤ K) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (he : 0 ≤ E) (h : y ≤ x + E) : G K y ≤ G K x + K * E := by
  have hk0 : 0 ≤ K := by linarith
  have hz := add_nonneg hx he
  apply (mono_x hk hy h).trans
  rw [add_comm (G K x), ← sub_le_iff_le_add, change_x hk hx hz,
    div_le_iff₀ (mul_pos (den hk hx) (den hk hz)), add_sub_cancel_left]
  have hb (z : ℝ) (hZ : 0 ≤ z) : 1 ≤ 1+(K-1)*z :=
    le_add_of_nonneg_right (mul_nonneg (sub_nonneg.mpr hk) hZ)
  exact le_mul_of_one_le_right (mul_nonneg hk0 he)
    (one_le_mul_of_one_le_of_one_le (hb _ hx) (hb _ hz))

/-- Subtract an affine function of log x. -/
def residual (K m x : ℝ) : ℝ := G K x - m * log x

def slope (K m x : ℝ) : ℝ :=
  (K*x - m*(1+(K-1)*x)^2) / (x*(1+(K-1)*x)^2)

lemma residual_deriv {K m x : ℝ} (hk : 1 ≤ K) (hx : 0 < x) :
    HasDerivAt (residual K m) (slope K m x) x := by
  have h := den hk hx.le
  have hg : HasDerivAt (G K) (K/(1+(K-1)*x)^2) x := by
    have num := (hasDerivAt_id' x).const_mul K
    have denom := ((hasDerivAt_id' x).const_mul (K-1)).const_add (1 : ℝ)
    exact (num.div denom h.ne').congr_deriv (by ring)
  apply (hg.sub ((Real.hasDerivAt_log hx.ne').const_mul m)).congr_deriv
  unfold slope
  field_simp [hx.ne', h.ne']
  ring

lemma mean {K a b : ℝ} (m : ℝ) (hk : 1 ≤ K) (ha : 0 < a) (hab : a ≤ b) :
    ∃ z ∈ Set.Icc a b,
      residual K m b - residual K m a = slope K m z * (b-a) := by
  rcases hab.eq_or_lt with heq | hlt
  · subst b
    exact ⟨a, ⟨le_rfl, le_rfl⟩, by ring⟩
  have hc : ContinuousOn (residual K m) (Set.Icc a b) :=
    fun x hx => (residual_deriv hk (ha.trans_le hx.1)).continuousAt.continuousWithinAt
  obtain ⟨z, hz, hs⟩ := exists_hasDerivAt_eq_slope (residual K m) (slope K m) hlt hc
    (fun _ hx => residual_deriv hk (ha.trans hx.1))
  exact ⟨z, ⟨hz.1.le, hz.2.le⟩, ((eq_div_iff (sub_pos.mpr hlt).ne').mp hs).symm⟩

/-- The supporting inequality used for (6). -/
theorem critical_line {x : ℝ} (hx : 0 < x) (hx1 : x ≤ 1) :
    1 ≤ residual 4 (1/3) x := by
  obtain ⟨z, hz, hs⟩ := mean (1/3) (show (1:ℝ) ≤ 4 by norm_num) hx hx1
  have hd : slope 4 (1/3) z ≤ 0 := by
    apply div_nonpos_of_nonpos_of_nonneg
    · nlinarith only [sq_nonneg (1-3*z)]
    · exact mul_nonneg (hx.le.trans hz.1) (sq_nonneg _)
  have h1 : residual 4 (1/3) 1 = 1 := by norm_num [residual, G]
  linarith only [h1, hs, mul_nonpos_of_nonpos_of_nonneg hd (sub_nonneg.mpr hx1)]

def coeff (K : ℝ) := 2*K/(K+1)^2

lemma factored {K : ℝ} (hk : 1 ≤ K) (z : ℝ) :
    slope K (coeff K) z =
      (2*z-1)*(K*(2-(K-1)^2*z)/((K+1)^2*(z*(1+(K-1)*z)^2))) := by
  have hh : K+1 ≠ 0 := by linarith
  unfold slope coeff
  rw [← mul_div_assoc, ← div_div ((2*z-1)*(K*(2-(K-1)^2*z))) ((K+1)^2)]
  congr 1
  field_simp [hh]
  ring

/-- A supporting line at one half, avoiding any finite Jensen hypothesis. -/
theorem half_line {K x : ℝ} (hk : 1 ≤ K) (hk2 : K ≤ 2) (hx : 0 < x) (hx1 : x ≤ 1) :
    K/(K+1) + coeff K * log 2 ≤ residual K (coeff K) x := by
  have base : residual K (coeff K) (1/2) = K/(K+1) + coeff K * log 2 := by
    unfold residual G
    rw [Real.log_div (by norm_num) (by norm_num), log_one, zero_sub, mul_neg, sub_neg_eq_add]
    congr 1
    rw [div_eq_div_iff (by linarith) (by linarith)]
    ring
  rw [← base]
  have nonneg (z : ℝ) (hz : 0 ≤ z) (hz1 : z ≤ 1) :
      0 ≤ K*(2-(K-1)^2*z)/((K+1)^2*(z*(1+(K-1)*z)^2)) := by
    have hsq : (K-1)^2 ≤ 1 := by nlinarith
    have ht : 0 ≤ 2-(K-1)^2*z := by
      linarith only [mul_le_mul_of_nonneg_right hsq hz, hz1]
    exact div_nonneg (mul_nonneg (by linarith) ht)
      (mul_nonneg (sq_nonneg _) (mul_nonneg hz (sq_nonneg _)))
  rcases le_total x (1/2) with hl | hr
  · obtain ⟨z, hz, hs⟩ := mean (coeff K) hk hx hl
    rw [factored hk] at hs
    have h := mul_nonpos_of_nonpos_of_nonneg
      (show 2*z-1 ≤ 0 by linarith [hz.2]) (nonneg z (hx.le.trans hz.1) (by linarith [hz.2]))
    linarith only [hs, mul_nonpos_of_nonpos_of_nonneg h (sub_nonneg.mpr hl)]
  · obtain ⟨z, hz, hs⟩ := mean (coeff K) hk (by norm_num) hr
    rw [factored hk] at hs
    have h := mul_nonneg
      (show 0 ≤ 2*z-1 by linarith [hz.1]) (nonneg z (by linarith [hz.1]) (hz.2.trans hx1))
    linarith only [hs, mul_nonneg h (sub_nonneg.mpr hr)]

variable {I U : Type*} [Fintype I]

/-- Combine the product bound in logarithmic form, the estimate on factorial
means and any supporting line for G after the log change of variable. -/
theorem transfer (f y : I → ℝ) (E K m b q : ℝ) (he : 0 ≤ E)
    (hk : 1 ≤ K) (hm : 0 ≤ m) (hf : ∀ i, 0 ≤ f i)
    (hy : ∀ i, 0 < y i) (hu : ∀ i, y i ≤ 1) (err : ∀ i, y i ≤ f i + E)
    (prod : -(Fintype.card I : ℝ) * log 2 ≤ ∑ i, log (y i))
    (line : ∀ x : ℝ, 0 < x → x ≤ 1 → b ≤ residual K m x)
    (cap : (∑ i, G K (f i)) ≤ q) :
    Fintype.card I * (b - m * log 2 - K*E) ≤ q := by
  have point (i : I) : b + m * log (y i) ≤ G K (f i) + K*E := by
    have h := line _ (hy i) (hu i)
    unfold residual at h
    linarith only [h, error hk (hf i) (hy i).le he (err i)]
  have h := sum_le_sum (s := univ) fun i _ => point i
  rw [sum_add_distrib, sum_add_distrib, sum_const, sum_const, card_univ,
    nsmul_eq_mul, nsmul_eq_mul, ← mul_sum] at h
  linarith only [cap, h, mul_le_mul_of_nonneg_left prod hm]

theorem ordinary (f y : I → ℝ) (E K q : ℝ) (he : 0 ≤ E)
    (hk : 1 ≤ K) (hk2 : K ≤ 2) (hf : ∀ i, 0 ≤ f i)
    (hy : ∀ i, 0 < y i) (hu : ∀ i, y i ≤ 1) (err : ∀ i, y i ≤ f i + E)
    (prod : -(Fintype.card I : ℝ) * log 2 ≤ ∑ i, log (y i))
    (cap : (∑ i, G K (f i)) ≤ q) :
    Fintype.card I * (K/(K+1) - K*E) ≤ q := by
  have hc : 0 ≤ coeff K := div_nonneg (by linarith) (sq_nonneg _)
  have h := transfer f y E K (coeff K) (K/(K+1) + coeff K * log 2) q
    he hk hc hf hy hu err prod (fun _ => half_line hk hk2) cap
  rwa [add_sub_cancel_right] at h

/-- The path inequality yields (9) when L is the number of coordinate blocks. -/
theorem pairs (f y : I → ℝ) (E L q : ℝ) (he : 0 ≤ E) (hl : 1 ≤ L)
    (hf : ∀ i, 0 ≤ f i) (hf1 : ∀ i, f i ≤ 1)
    (hy : ∀ i, 0 < y i) (hu : ∀ i, y i ≤ 1) (err : ∀ i, y i ≤ f i + E)
    (prod : -(Fintype.card I : ℝ) * log 2 ≤ ∑ i, log (y i))
    (path : (∑ i, f i * (1-f i)) ≤ L * (q - ∑ i, f i)) :
    Fintype.card I * (1/2 + 1/(4*L+2) - (1+1/L)*E) ≤ q := by
  have hL : 0 < L := by linarith
  have hn : 0 ≤ 1/L := by positivity
  have h1 : 1/L ≤ 1 := by rwa [div_le_iff₀ hL, one_mul]
  have cap : (∑ i, G (1+1/L) (f i)) ≤ q := by
    apply (sum_le_sum (s := univ) (fun i _ => one_step hn (hf i) (hf1 i))).trans
    simp_rw [mul_assoc (1/L) (f _) (1-f _)]
    rw [sum_add_distrib, ← mul_sum, one_div, ← div_eq_inv_mul]
    rw [← le_sub_iff_add_le', div_le_iff₀ hL, mul_comm]
    exact path
  have h := ordinary f y E (1+1/L) q he (by linarith) (by linarith) hf hy hu err prod cap
  have eq : (1+1/L)/(1+1/L+1) = 1/2+1/(4*L+2) := by
    rw [div_eq_iff (by linarith)]
    field_simp [hL.ne', show 4*L+2 ≠ 0 by linarith]
    ring
  rwa [eq] at h

section Balls
variable [Fintype U] [DecidableEq U] [Nonempty U]

def density (A : Finset U) := (A.card : ℝ) / Fintype.card U

omit [DecidableEq U] in
lemma density_bounds (A : Finset U) : 0 ≤ density A ∧ density A ≤ 1 := by
  have hp : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  exact ⟨div_nonneg (Nat.cast_nonneg _) hp.le,
    (div_le_one hp).mpr (Nat.cast_le.mpr (card_le_univ A))⟩

/-- Equation (7), counting every center even when requests coincide. -/
lemma centers (A : I → Finset U) (q : ℝ)
    (cap : ∀ u, ((univ.filter fun i => u ∈ A i).card : ℝ) ≤ q) :
    (∑ i, density (A i)) ≤ q := by
  have one (i : I) : (∑ u, if u ∈ A i then (1 : ℝ) else 0) = (A i).card := by
    rw [sum_boole]
    simp
  have h := sum_le_sum (s := univ) fun u _ => cap u
  simp only [← sum_boole, sum_const, card_univ, nsmul_eq_mul] at h
  rw [sum_comm] at h
  simp_rw [one] at h
  have hp : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  simp only [density, div_eq_mul_inv, ← sum_mul]
  rwa [← div_eq_mul_inv, div_le_iff₀ hp, mul_comm q]

/-- A i n is the closed n-neighborhood of the support of i. Use s = √(2/d).
The one-step estimate, the original batch cap, the factorial ratio estimate
and the logarithmic permutation count are hypotheses. -/
theorem balls (A : I → ℕ → Finset U) (y : I → ℝ) (E s q : ℝ) (r : ℕ)
    (he : 0 ≤ E) (hs : 0 ≤ s)
    (step : ∀ i n, density (A i n) + s*density (A i n)*(1-density (A i n)) ≤
      density (A i (n+1)))
    (cap : ∀ u, ((univ.filter fun i => u ∈ A i r).card : ℝ) ≤ q)
    (hy : ∀ i, 0 < y i) (hu : ∀ i, y i ≤ 1) (err : ∀ i, y i ≤ density (A i 0) + E)
    (prod : -(Fintype.card I : ℝ) * log 2 ≤ ∑ i, log (y i)) :
    (∀ K : ℝ, 1 ≤ K → K ≤ 2 → K ≤ (1+s)^r →
      Fintype.card I * (K/(K+1) - K*E) ≤ q) ∧
    (4 ≤ (1+s)^r → Fintype.card I * (1 - log 2/3 - 4*E) ≤ q) := by
  let f := fun i => density (A i 0)
  have hf : ∀ i, 0 ≤ f i := fun i => (density_bounds _).1
  have hg (K : ℝ) (hk : 1 ≤ K) (hle : K ≤ (1+s)^r) :
      (∑ i, G K (f i)) ≤ q := by
    apply le_trans _ (centers (fun i => A i r) q cap)
    apply sum_le_sum
    intro i _
    apply (mono_K hk hle (hf i) (density_bounds _).2).trans
    exact expand (fun n => density (A i n)) s hs
      (fun _ => (density_bounds _).1) (fun _ => (density_bounds _).2) (step i) r
  constructor
  · exact fun K hk hk2 hle => ordinary f y E K q he hk hk2 hf hy hu err prod (hg K hk hle)
  · intro hl
    have hh := transfer f y E 4 (1/3) 1 q he (by norm_num) (by norm_num) hf hy hu
      err prod (fun _ => critical_line) (hg 4 (by norm_num) hl)
    linarith only [hh]

end Balls

#print axioms expand
#print axioms critical_line
#print axioms half_line
#print axioms transfer
#print axioms ordinary
#print axioms pairs
#print axioms centers
#print axioms balls

end
end CubeReports
