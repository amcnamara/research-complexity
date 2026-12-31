import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Tactic.Linarith

/-! Aggregate the positive and inverse moments on the success event.
The weights have mass p. No conditioning or independence is assumed here. -/

namespace TwoHits

open Real Finset
variable {Ω : Type*} [Fintype Ω]

private theorem average (μ y : Ω → ℝ) (p b : ℝ) (hp : 0 < p)
    (hμ : ∀ i, 0 ≤ μ i) (mass : ∑ i, μ i = p)
    (moment : ∑ i, μ i * exp (y i) ≤ exp b) :
    ∑ i, μ i * y i ≤ p * (b - log p) := by
  let z := b - log p
  have eq : p * exp z = exp b := by
    unfold z
    rw [exp_sub, exp_log hp, mul_div_cancel₀ _ hp.ne']
  have pt (i : Ω) : (y i - z + 1) * exp z ≤ exp (y i) := by
    apply le_trans (mul_le_mul_of_nonneg_right (add_one_le_exp _) (exp_pos _).le)
    rw [← exp_add, sub_add_cancel]
  have h : (∑ i, μ i * (y i - z + 1)) * exp z ≤ p * exp z := by
    rw [eq, sum_mul]
    apply le_trans _ moment
    apply sum_le_sum
    intro i _
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (pt i) (hμ i)
  have t := le_of_mul_le_mul_right h (exp_pos z)
  simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib,
    ← sum_mul, mass] at t
  change ∑ i, μ i * y i ≤ p * z
  linarith

private theorem numerical (m d p : ℝ) (hm : 0 < m) (hp : 0 < p) (hp' : p ≤ 1)
    (h : 2 * log p ≤ (log (3/2) / m) * d + m * log (431/432)) :
    m^2/288 ≤ d + 4*m*logb 2 (1/p) := by
  have hc : 0 < log (3/2) := log_pos (by norm_num)
  have hc' : log (3/2) ≤ 1/2 := by
    linarith [log_le_sub_one_of_pos (show (0:ℝ) < 3/2 by norm_num)]
  have hq : log (431/432) ≤ -(log (3/2))/288 := by
    linarith [log_le_sub_one_of_pos (show (0:ℝ) < 431/432 by norm_num)]
  have h2 : 0 < log 2 := log_pos (by norm_num)
  have hl : log 2 ≤ 2 * log (3/2) := by
    have hl' := log_le_log (show (0:ℝ) < 2 by norm_num)
      (show (2:ℝ) ≤ (3/2)^2 by norm_num)
    rw [log_pow] at hl'
    simpa using hl'
  have hp0 : 0 ≤ -log p := neg_nonneg.mpr (log_nonpos hp.le hp')
  have hb : -log p ≤ (2 * log (3/2)) * logb 2 (1/p) := by
    rw [logb, one_div, log_inv]
    have := mul_le_mul_of_nonneg_right hl (div_nonneg hp0 h2.le)
    rwa [mul_div_cancel₀ _ h2.ne'] at this
  have hu := mul_le_mul_of_nonneg_left h hm.le
  rw [mul_add, ← mul_assoc m (log (3/2) / m) d, mul_div_cancel₀ _ hm.ne'] at hu
  apply le_of_mul_le_mul_left _ hc
  linarith only [hu, mul_le_mul_of_nonneg_left hb hm.le,
    mul_le_mul_of_nonneg_left hq (sq_nonneg m)]

/-- μ is the original distribution restricted to success. The two inputs
on the means are the containment bound and the mask comparison. -/
theorem density (μ F M G Z : Ω → ℝ) (m d p : ℝ)
    (hm : 0 < m) (hp : 0 < p) (hp' : p ≤ 1)
    (hμ : ∀ i, 0 ≤ μ i) (mass : ∑ i, μ i = p)
    (outside : ∀ i, F i ≤ G i)
    (hide : ∑ i, μ i * M i ≤ ∑ i, μ i * Z i)
    (joint : ∑ i, μ i * exp (log (3/2) / m * (G i + Z i)) ≤ exp (log (3/2) / m * d))
    (prediction : ∑ i, μ i * exp (-(log (3/2) / m) * (F i + M i)) ≤
       exp (m * log (431/432))) :
    m^2/288 ≤ d + 4*m*logb 2 (1/p) := by
  let c := log (3/2) / m
  have hc : 0 ≤ c := div_nonneg (log_nonneg (by norm_num)) hm.le
  have a := average μ (fun i => c * (G i + Z i)) p (c*d) hp hμ mass joint
  have b := average μ (fun i => -c * (F i + M i)) p (m * log (431/432)) hp hμ mass prediction
  have s : ∑ i, μ i * F i ≤ ∑ i, μ i * G i :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (outside i) (hμ i)
  have agg (x y : Ω → ℝ) (u : ℝ) :
      ∑ i, μ i * (u * (x i + y i)) =
        u * ((∑ i, μ i * x i) + ∑ i, μ i * y i) := by
    rw [← sum_add_distrib, mul_sum]
    apply sum_congr rfl
    intro i _
    rw [← mul_add, mul_left_comm]
  rw [agg] at a b
  apply numerical m d p hm hp hp'
  apply le_of_mul_le_mul_left _ hp
  change p * (2 * log p) ≤ p * (c * d + m * log (431 / 432))
  linarith only [a, b, mul_le_mul_of_nonneg_left (add_le_add s hide) hc]

/-- The union calculation uses only the claimed coefficient 5.
N is the number of ordered disjoint cells, and hits i are the cells
coverable by the ith space (allowing a different function for each). -/
theorem list_bound {ι α : Type*} [DecidableEq α] (s : Finset ι) (hits : ι → Finset α)
    (m N : ℝ) (d : ι → ℝ) (hm : 0 < m) (hN : 0 < N)
    (width : (s.card : ℝ) ≤ (2:ℝ)^(m/5760))
    (dim : ∀ i ∈ s, d i ≤ m^2/576)
    (bound : ∀ i ∈ s, 0 < (hits i).card / N →
      m^2/288 ≤ d i + 5*m*logb 2 (1/((hits i).card / N))) :
    ((s.biUnion hits).card : ℝ) / N ≤ (2:ℝ)^(-m/5760) := by
  have cell (i : ι) (hi : i ∈ s) :
      ((hits i).card : ℝ) / N ≤ (2:ℝ)^(-m/2880) := by
    by_cases hp : 0 < (hits i).card / N
    · have b := bound i hi hp
      rw [one_div, logb_inv] at b
      apply (logb_le_iff_le_rpow (by norm_num : (1:ℝ) < 2) hp).mp
      apply le_of_mul_le_mul_left _ hm
      linarith [dim i hi]
    · exact (not_lt.mp hp).trans (rpow_nonneg (by norm_num) _)
  calc
    _ ≤ (∑ i ∈ s, ((hits i).card : ℝ)) / N := by
      apply div_le_div_of_nonneg_right _ hN.le
      exact_mod_cast (card_biUnion_le (s := s) (t := hits))
    _ ≤ (s.card : ℝ) * (2:ℝ)^(-m/2880) := by
      rw [sum_div]
      simpa only [nsmul_eq_mul] using
        sum_le_card_nsmul s (fun i => ((hits i).card : ℝ) / N) _ cell
    _ ≤ (2:ℝ)^(m/5760) * (2:ℝ)^(-m/2880) :=
      mul_le_mul_of_nonneg_right width (rpow_nonneg (by norm_num) _)
    _ = _ := by
      rw [← rpow_add (by norm_num : (0:ℝ) < 2)]
      congr 1
      ring

#print axioms TwoHits.density
#print axioms TwoHits.list_bound

end TwoHits
