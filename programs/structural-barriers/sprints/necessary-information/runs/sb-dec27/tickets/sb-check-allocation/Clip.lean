import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
namespace AllocationCheck
open Finset Real

/-! The variable r is the smaller posterior probability of a bit.
The clipped error min(z,r) is used before averaging, so correlations
between different coordinates' errors are unrestricted. -/

def divergence (r : ℝ) := (1 - 2*r) * log ((1-r) / r)
def level (D : ℝ) := exp (-2 - 6*D)

private theorem log_six : log 6 ≤ 2 := by
  rw [log_le_iff_le_exp (by norm_num : (0 : ℝ) < 6)]
  have h : (6:ℝ)/5 ≤ exp (1/5) := by linarith [add_one_le_exp (1/5)]
  have p := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 6/5) h 10
  rw [← exp_nat_mul, show (↑(10:ℕ) : ℝ) * (1/5) = 2 by norm_num] at p
  exact le_trans (by norm_num) p

/-- The expected signed log odds conditionally dominate twice squared bias. -/
theorem quadratic {r : ℝ} (hp : 0 < r) (hh : r ≤ 1/2) :
    2 * (1-2*r)^2 ≤ divergence r := by
  have b : 0 ≤ 1-2*r := by linarith
  have h := le_log_one_add_of_nonneg (div_nonneg b hp.le)
  rw [show 1 + (1-2*r)/r = (1-r)/r by field_simp; ring,
      show 2 * ((1-2*r)/r) / ((1-2*r)/r + 2) = 2 * (1-2*r) by
        rw [show (1-2*r)/r + 2 = 1/r by field_simp]
        field_simp] at h
  unfold divergence
  nlinarith only [mul_le_mul_of_nonneg_left h b]

private theorem log_loss {r : ℝ} (hp : 0 < r) (hh : r ≤ 1/2) :
    -log r ≤ divergence r + 2 := by
  have q : 0 < 1-r := by linarith
  have h := log_le_sub_one_of_pos (div_pos q hp)
  rw [log_div q.ne' hp.ne'] at h
  have a := mul_le_mul_of_nonneg_left h hp.le
  rw [mul_sub r ((1-r)/r), mul_div_cancel₀ _ hp.ne', mul_one] at a
  have b := one_sub_inv_le_log_of_pos q
  have c : (1-r)⁻¹ ≤ 1+2*r := by
    rw [inv_le_iff_one_le_mul₀ q]
    nlinarith
  unfold divergence
  rw [log_div q.ne' hp.ne']
  nlinarith only [b, c, a, hp]

private theorem charge_nonneg {r : ℝ} (hp : 0 < r) (hh : r ≤ 1/2) :
    0 ≤ divergence r :=
  le_trans (by positivity) (quadratic hp hh)

private theorem noise {δ : ℝ} (hp : 0 < δ) (hh : δ ≤ 1/2) :
    δ * log ((1+δ)/(1-δ)) ≤ 3 * δ^2 := by
  have q : 0 < 1-δ := by linarith
  have a := log_le_sub_one_of_pos (show 0 < 1+δ by linarith)
  have b := one_sub_inv_le_log_of_pos q
  have c : (1-δ)⁻¹ ≤ 1+2*δ := by
    rw [inv_le_iff_one_le_mul₀ q]
    nlinarith
  rw [log_div (by linarith) q.ne']
  have h : log (1+δ) - log (1-δ) ≤ 3*δ := by linarith
  nlinarith only [mul_le_mul_of_nonneg_left h hp.le]

variable {I Ω : Type}

/-- Clip at the coordinate's own level. This is a pointwise form of
Markov's inequality that avoids choosing any simultaneous good event. -/
private theorem clip_point {r D : ℝ} (hp : 0 < r) (hh : r ≤ 1/2) (pos : 0 < D) :
    (6*D - divergence r) * level D ≤ 6*D * min (level D) r := by
  have u : 0 < level D := exp_pos _
  rcases le_total (divergence r) (6*D) with h | h
  · have small : level D ≤ r := by
      have hp' : -2 - 6*D ≤ log r := by linarith only [h, log_loss hp hh]
      simpa only [exp_log hp] using exp_le_exp.mpr hp'
    rw [min_eq_left small]
    exact mul_le_mul_of_nonneg_right (sub_le_self _ (charge_nonneg hp hh)) u.le
  · exact (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h) u.le).trans
      (mul_nonneg (by positivity) (le_min u.le hp.le))

def risk (S : Finset I) (r : I → ℝ) := (1 - ∏ i ∈ S, (1-2*r i)) / 2

private theorem clip_set (S : Finset I) (r z : I → ℝ)
    (hr : ∀ i, 0 < r i) (hh : ∀ i, r i ≤ 1/2) :
    (∑ i ∈ S, min (z i) (r i)) ≤ (1 + 2 * ∑ i ∈ S, z i) * risk S r := by
  let a := ∑ i ∈ S, min (z i) (r i)
  let B := ∏ i ∈ S, (1-2*r i)
  have b0 (i : I) : 0 ≤ 1-2*r i := by linarith [hh i]
  have b1 (i : I) : 1-2*r i ≤ 1 := by linarith [hr i]
  have b : B ≤ 1 := prod_le_one (fun i _ => b0 i) (fun i _ => b1 i)
  have e : B ≤ exp (-(2*a)) := by
    unfold a B
    rw [← neg_mul, mul_sum, exp_sum]
    refine prod_le_prod (fun i _ => b0 i) fun i _ => ?_
    linarith only [min_le_right (z i) (r i), add_one_le_exp (-2 * min (z i) (r i))]
  have be := mul_le_mul_of_nonneg_left e (exp_pos (2*a)).le
  rw [← exp_add, add_neg_cancel, exp_zero] at be
  have close : (1+2*a)*B ≤ 1 := by
    have small : 1+2*a ≤ exp (2*a) := by linarith [add_one_le_exp (2*a)]
    have hb : 0 ≤ B := prod_nonneg fun i _ => b0 i
    exact (mul_le_mul_of_nonneg_right small hb).trans be
  have h : a ≤ ∑ i ∈ S, z i := sum_le_sum fun i _ => min_le_left _ _
  change a ≤ (1 + 2 * ∑ i ∈ S, z i) * ((1-B)/2)
  nlinarith only [close, mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr b)]

def price (t : Finset Ω) (w r : Ω → ℝ) : ℝ :=
  ∑ h ∈ t, w h * divergence (r h)

private theorem clip_avg (t : Finset Ω) (w r : Ω → ℝ) (D : ℝ)
    (hw : ∀ h ∈ t, 0 ≤ w h) (mass : ∑ h ∈ t, w h = 1)
    (hp : ∀ h ∈ t, 0 < r h) (hh : ∀ h ∈ t, r h ≤ 1/2)
    (eq : price t w r = D) (pos : 0 < D) :
    (5/6) * level D ≤ ∑ h ∈ t, w h * min (level D) (r h) := by
  have p : ((6*D)*(∑ h ∈ t, w h) - price t w r) * level D ≤
      (6*D) * ∑ h ∈ t, w h * min (level D) (r h) := by
    rw [price, mul_sum, ← sum_sub_distrib, sum_mul, mul_sum]
    refine sum_le_sum fun h ht => ?_
    have a := clip_point (hp h ht) (hh h ht) pos
    linarith only [mul_le_mul_of_nonneg_left a (hw h ht)]
  rw [mass, eq] at p
  apply le_of_mul_le_mul_left _ (show 0 < 6*D by positivity)
  linarith only [p]

private theorem price_floor (S : Finset I) {i : I} (hi : i ∈ S)
    (t : Finset Ω) (w : Ω → ℝ) (r : Ω → I → ℝ)
    (hw : ∀ h ∈ t, 0 ≤ w h) (mass : ∑ h ∈ t, w h = 1)
    (hp : ∀ h ∈ t, ∀ j, 0 < r h j) (hh : ∀ h ∈ t, ∀ j, r h j ≤ 1/2)
    (good : (∑ h ∈ t, w h * risk S (r h)) ≤ 1/3) :
    2/9 ≤ price t w (fun h => r h i) := by
  classical
  have p : (10/9)*(∑ h ∈ t, w h) - (8/3)*(∑ h ∈ t, w h * risk S (r h))
      ≤ price t w (fun h => r h i) := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib]
    refine sum_le_sum fun h ht => ?_
    have nonneg (j : I) : 0 ≤ 1 - 2*r h j := by linarith [hh h ht j]
    have b : (∏ j ∈ S, (1-2*r h j)) ≤ 1-2*r h i := by
      rw [← mul_prod_erase _ _ hi]
      apply mul_le_of_le_one_right (nonneg _)
      refine prod_le_one (fun j _ => nonneg j) fun j _ => ?_
      linarith [hp h ht j]
    have slope : 10/9 - (8/3)*risk S (r h) ≤ divergence (r h i) := by
      unfold risk
      nlinarith only [b, quadratic (hp h ht i) (hh h ht i), sq_nonneg (1-2*r h i-1/3)]
    linarith only [mul_le_mul_of_nonneg_left slope (hw h ht)]
  rw [mass] at p
  linarith only [p, good]

private theorem common (S : Finset I) (t : Finset Ω) (w : Ω → ℝ)
    (r : Ω → I → ℝ) (D : I → ℝ) (ε : ℝ)
    (hw : ∀ h ∈ t, 0 ≤ w h) (mass : ∑ h ∈ t, w h = 1)
    (hp : ∀ h ∈ t, ∀ i, 0 < r h i) (hh : ∀ h ∈ t, ∀ i, r h i ≤ 1/2)
    (eq : ∀ i, price t w (fun h => r h i) = D i)
    (cap : ε ≤ 1/3) (good : (∑ h ∈ t, w h * risk S (r h)) ≤ ε) :
    ∑ i ∈ S, level (D i) / 6 ≤ ε := by
  let a := ∑ i ∈ S, level (D i)
  have pos : 0 ≤ a := sum_nonneg fun i _ => (exp_pos _).le
  have total : (5/6) * a ≤ (1 + 2*a) * ε := by
    calc
      _ = ∑ i ∈ S, (5/6) * level (D i) := mul_sum _ _ _
      _ ≤ ∑ i ∈ S, ∑ h ∈ t, w h * min (level (D i)) (r h i) := by
        refine sum_le_sum fun i hi => ?_
        have floor := price_floor S hi t w r hw mass hp hh (good.trans cap)
        rw [eq] at floor
        exact clip_avg t w (fun h => r h i) (D i) hw mass
          (fun h ht => hp h ht i) (fun h ht => hh h ht i) (eq i) (by linarith)
      _ ≤ (1 + 2*a) * ∑ h ∈ t, w h * risk S (r h) := by
        rw [sum_comm, mul_sum]
        refine sum_le_sum fun h ht => ?_
        rw [← mul_sum, mul_left_comm]
        exact mul_le_mul_of_nonneg_left
          (clip_set S (r h) (fun i => level (D i)) (hp h ht) (hh h ht)) (hw h ht)
      _ ≤ _ := mul_le_mul_of_nonneg_left good (by linarith)
  simp only [div_eq_mul_inv, ← sum_mul]
  change a * (6:ℝ)⁻¹ ≤ ε
  nlinarith only [total, mul_le_mul_of_nonneg_left cap pos]

/-- A single vector satisfies all set constraints. The experiment enters
through the expected signed log odds and the full-history Bayes risks.
N is the vector of expected read counts including all random choices. -/
theorem allocate (F : Finset (Finset I)) (U : Finset I)
    (covered : ∀ i ∈ U, ∃ S ∈ F, i ∈ S)
    (t : Finset Ω) (w : Ω → ℝ) (r : Ω → I → ℝ) (N : I → ℝ)
    (δ : ℝ) (ε : Finset I → ℝ) (hd : 0 < δ) (hd' : δ ≤ 1/2)
    (hw : ∀ h ∈ t, 0 ≤ w h) (mass : ∑ h ∈ t, w h = 1)
    (hp : ∀ h ∈ t, ∀ i, 0 < r h i) (hh : ∀ h ∈ t, ∀ i, r h i ≤ 1/2)
    (hn : ∀ i ∈ U, 0 ≤ N i)
    (signed : ∀ i ∈ U, price t w (fun h => r h i) =
      δ * log ((1+δ)/(1-δ)) * N i)
    (cap : ∀ S ∈ F, ε S ≤ 1/3)
    (good : ∀ S ∈ F, (∑ h ∈ t, w h * risk S (r h)) ≤ ε S) :
    ∃ e : I → ℝ, (∀ i, 0 < e i) ∧ (∀ S ∈ F, ∑ i ∈ S, e i ≤ ε S) ∧
      (∑ i ∈ U, log (1 / e i)) ≤ 72 * δ^2 * ∑ i ∈ U, N i := by
  let D (i : I) := price t w (fun h => r h i)
  refine ⟨fun i => level (D i)/6, fun i => div_pos (exp_pos _) (by norm_num), ?_, ?_⟩
  · intro S hS
    exact common S t w r D _ hw mass hp hh (fun _ => rfl) (cap S hS) (good S hS)
  · rw [mul_sum]
    refine sum_le_sum fun i hi => ?_
    obtain ⟨S, hS, mem⟩ := covered i hi
    have floor : 2/9 ≤ D i := price_floor S mem t w r hw mass hp hh
      ((good S hS).trans (cap S hS))
    have top : D i ≤ 3 * δ^2 * N i := (signed i hi).le.trans
      (mul_le_mul_of_nonneg_right (noise hd hd') (hn i hi))
    change log (1 / (level (D i) / 6)) ≤ 72 * δ^2 * N i
    rw [level, one_div, log_inv, log_div (exp_pos _).ne' (by norm_num), log_exp]
    linarith only [floor, top, log_six]

#print axioms quadratic
#print axioms allocate
end AllocationCheck
