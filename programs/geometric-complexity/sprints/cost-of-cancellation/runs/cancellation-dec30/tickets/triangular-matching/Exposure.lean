import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- The analytic part of the one-step exposure estimate. The proof takes the
   entropy chain rule and the mutual information bound as hypotheses. -/
namespace MatchingExposure

open Real Set Finset

noncomputable def excess (s u x : ℝ) :=
  x * (log x - log u) - x + u - s / 4 * (x-u)^2

noncomputable def slopeAt (s u x : ℝ) :=
  log x - log u - s / 2 * (x-u)

theorem slope (s u x : ℝ) (hx : 0 < x) :
    HasDerivAt (excess s u) (slopeAt s u x) x := by
  have h := (((((hasDerivAt_id' x).mul ((hasDerivAt_log hx.ne').sub_const (log u))).sub
    (hasDerivAt_id' x)).add_const u).sub
    ((((hasDerivAt_id' x).sub_const u).pow 2).const_mul (s / 4)))
  unfold excess slopeAt
  convert h using 1
  field_simp
  ring

theorem upperSlope {s x u : ℝ} (hu : 0 < u) (hx : 0 < x)
    (h : x ≤ u) (bound : s*u ≤ 2) : slopeAt s u x ≤ 0 := by
  have p := log_le_sub_one_of_pos (div_pos hx hu)
  rw [log_div hx.ne' hu.ne'] at p
  have q : log x - log u + 1 ≤ x / u := by linarith
  have r := (le_div_iff₀ hu).mp q
  have a := mul_nonneg (sub_nonneg.mpr bound) (sub_nonneg.mpr h)
  unfold slopeAt
  apply nonpos_of_mul_nonpos_left _ hu
  nlinarith

theorem pointwise {s x u : ℝ} (hu : 0 < u) (hx : 0 ≤ x)
    (bu : s*u ≤ 2) (bx : s*x ≤ 2) :
    s / 4 * (x-u)^2 ≤ x * (log x - log u) - x + u := by
  suffices h : 0 ≤ excess s u x by
    unfold excess at h
    linarith
  have atU : excess s u u = 0 := by simp [excess]
  rcases hx.eq_or_lt with h | hp
  · subst x
    unfold excess
    nlinarith [mul_nonneg hu.le (sub_nonneg.mpr bu)]
  rcases lt_trichotomy x u with h | h | h
  · obtain ⟨y, hy, hder⟩ := exists_hasDerivAt_eq_slope (excess s u) (slopeAt s u) h
      (fun y hy => (slope s u y (hp.trans_le hy.1)).continuousAt.continuousWithinAt)
      (fun y hy => slope s u y (hp.trans hy.1))
    have q := upperSlope hu (hp.trans hy.1) hy.2.le bu
    rw [hder, atU] at q
    linarith [(div_le_iff₀ (sub_pos.mpr h)).mp q]
  · rw [h, atU]
  · obtain ⟨y, hy, hder⟩ := exists_hasDerivAt_eq_slope (excess s u) (slopeAt s u) h
      (fun y hy => (slope s u y (hu.trans_le hy.1)).continuousAt.continuousWithinAt)
      (fun y hy => slope s u y (hu.trans hy.1))
    have by' : s*y ≤ 2 := by
      rcases le_total s 0 with hs | hs
      · exact (mul_nonpos_of_nonpos_of_nonneg hs (hu.trans hy.1).le).trans (by norm_num)
      · exact (mul_le_mul_of_nonneg_left hy.2.le hs).trans bx
    have neg := upperSlope (hu.trans hy.1) hu hy.1.le by'
    have q : 0 ≤ slopeAt s u y := by unfold slopeAt at *; linarith
    rw [hder, atU, sub_zero] at q
    linarith [(le_div_iff₀ (sub_pos.mpr h)).mp q]


/-- s, u and f are the remaining vertex count, mass of a uniform edge and
    probability that two independent uniform edges are disjoint. -/
theorem nextEdge {ι : Type*} [Fintype ι] (p : ι → ℝ) (s u f A B : ℝ)
    (hu : 0 < u) (hs : 0 < s) (bu : s*u ≤ 2)
    (hp : ∀ i, 0 ≤ p i ∧ s*p i ≤ 2)
    (mass : ∑ i, p i = ∑ _i : ι, u)
    (hf : 1 / 2 ≤ f)
    (cost : A = ∑ i, p i * (log (p i) - log u))
    (chain : A - log ((f + (∑ i, (p i)^2) - ∑ _i : ι, u^2) / f) ≤ B) :
    (1 - 8/s) * A ≤ B := by
  let V := ∑ i, (p i - u)^2
  have hv : 0 ≤ V := sum_nonneg fun i _ => sq_nonneg _
  have kl : s / 4 * V ≤ A := by
    have step := sum_le_sum (s := univ) (fun i _ =>
      pointwise hu (hp i).1 bu (hp i).2)
    rw [← mul_sum, sum_add_distrib, sum_sub_distrib, mass, ← cost] at step
    change s / 4 * (∑ i, (p i - u)^2) ≤ A
    linarith
  have identity : f + (∑ i, (p i)^2) - (∑ _i : ι, u^2) = f + V := by
    have aux : (∑ i, p i * (2*u)) = ∑ _i : ι, u * (2*u) := by
      rw [← sum_mul, ← sum_mul, mass]
    have var : V = (∑ i, (p i)^2) - (∑ i, p i * (2*u)) + (∑ _i : ι, u^2) := by
      rw [← sum_sub_distrib, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      ring
    rw [var, aux]
    simp only [sum_const, nsmul_eq_mul]
    ring
  rw [identity] at chain
  have pos : 0 < f := by linarith
  have logBound : log ((f + V) / f) ≤ 2 * V := by
    apply (log_le_sub_one_of_pos (div_pos (by linarith) pos)).trans
    rw [sub_le_iff_le_add, div_le_iff₀ pos]
    nlinarith [mul_nonneg hv (sub_nonneg.mpr hf)]
  have b : A - 2 * V ≤ B := by linarith
  rw [sub_mul, one_mul, div_mul_eq_mul_div, sub_le_comm, le_div_iff₀ hs]
  nlinarith [mul_le_mul_of_nonneg_right b hs.le]

#print axioms MatchingExposure.pointwise
#print axioms MatchingExposure.nextEdge

end MatchingExposure
