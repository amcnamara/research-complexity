import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! A finite change of measure for the public-coin table problem.
    P is the actual law, Q the comparison law, and g the score.
    Information in this file is measured in nats. -/

namespace ChainBias

open Real Finset

/-- Convexity at half the argument uses a second moment at full scale. -/
theorem exp_score (s a : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1) :
    exp (s * a) ≤ 2 + 2 * exp s * a ^ 2 := by
  have h := convexOn_exp.2 (Set.mem_univ (0 : ℝ)) (Set.mem_univ (s / 2))
    (sub_nonneg.mpr hb) ha (by ring : 1 - a + a = 1)
  simp only [smul_eq_mul, mul_zero, zero_add, exp_zero, mul_one] at h
  have h' : exp (a * (s / 2)) ≤ 1 + a * exp (s / 2) := by linarith
  have hs := pow_le_pow_left₀ (exp_pos _).le h' 2
  have he : exp (s * a) = exp (a * (s / 2)) ^ 2 := by
    rw [sq, ← exp_add]
    congr 1
    ring
  have hf : exp s = exp (s / 2) ^ 2 := by
    rw [sq, ← exp_add]
    congr 1
    ring
  rw [he, hf]
  nlinarith only [hs, sq_nonneg (1 - a * exp (s / 2))]

private theorem tangent (p q z : ℝ) (hp : 0 ≤ p) (hq : 0 < q) :
    p * z - p * log (p / q) + p ≤ q * exp z := by
  rcases hp.eq_or_lt with h|h
  · subst p
    simpa using (mul_nonneg hq.le (exp_pos z).le)
  have ht := mul_le_mul_of_nonneg_left (add_one_le_exp (z - log (p / q))) hp
  rw [exp_sub, exp_log (div_pos h hq)] at ht
  calc
    _ = p * (z - log (p / q) + 1) := by ring
    _ ≤ p * (exp z / (p / q)) := ht
    _ = _ := by field_simp; ring

/-- No lower bound on any individual posterior mass or score is assumed.
    Restrict the ground set to the support of Q. -/
theorem change_measure {ι : Type*} (S : Finset ι) (P Q g : ι → ℝ) (d : ℝ)
    (hd : 0 ≤ d) (hp : ∀ i ∈ S, 0 ≤ P i) (hq : ∀ i ∈ S, 0 < Q i)
    (hP : ∑ i ∈ S, P i = 1) (hQ : ∑ i ∈ S, Q i = 1)
    (hg : ∀ i ∈ S, 0 ≤ g i ∧ g i ≤ 1)
    (hs : 1 / 3 ≤ ∑ i ∈ S, P i * g i)
    (hkl : ∑ i ∈ S, P i * log (P i / Q i) ≤ d) :
    1 ≤ 64 * exp (3 * d) * ∑ i ∈ S, Q i * (g i) ^ 2 := by
  let s := 3 * (d + log 4)
  have hlog : 0 ≤ log 4 := log_nonneg (by norm_num)
  have sn : 0 ≤ s := by unfold s; linarith
  have e4 : exp (log 4) = 4 := exp_log (by norm_num)
  have et : exp s = 64 * exp (3 * d) := by
    rw [show s = 3 * d + (log 4 + log 4 + log 4) by unfold s; ring,
      exp_add, exp_add, exp_add, e4]
    ring
  have bound : (∑ i ∈ S, (s * (P i * g i) - log 4 * P i -
        P i * log (P i / Q i) + P i)) ≤
      ∑ i ∈ S, ((1 / 2) * Q i + (exp s / 2) * (Q i * (g i) ^ 2)) := by
    refine sum_le_sum fun i hi => ?_
    have ht := tangent (P i) (Q i) (s * g i - log 4) (hp i hi) (hq i hi)
    rw [exp_sub, e4] at ht
    have hb := mul_le_mul_of_nonneg_left
      (exp_score s (g i) (hg i hi).1 (hg i hi).2) (hq i hi).le
    linarith only [ht, hb]
  simp only [sum_add_distrib, sum_sub_distrib, ← Finset.mul_sum, hP, hQ] at bound
  rw [← et]
  have se : s * (1 / 3) = d + log 4 := by unfold s; ring
  linarith only [bound, hkl, mul_le_mul_of_nonneg_left hs sn, se]

#print axioms exp_score
#print axioms change_measure

end ChainBias
