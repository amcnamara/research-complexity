import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite inequalities used to pass from a weighted rectangle estimate to
   the coverage of one-crossing rows. No independence of the events is used. -/
namespace MatchingCoverage

open Real Finset

variable {ι : Type*} [Fintype ι]

theorem logCost {x : ℝ} (hx : 0 ≤ x) : x - 1 ≤ x * log x := by
  rcases hx.eq_or_lt with h | h
  · subst x
    norm_num
  have b := mul_le_mul_of_nonneg_left (one_sub_inv_le_log_of_pos h) hx
  rwa [mul_sub, mul_one, mul_inv_cancel₀ h.ne'] at b

theorem tiltTerm {p q f : ℝ} (hp : 0 ≤ p) (hq : 0 < q) (hf : 0 < f) :
    p * log f - q * (f - 1) + (p - q) ≤ p * (log p - log q) := by
  rcases hp.eq_or_lt with h | h
  · subst p
    nlinarith [mul_pos hq hf]
  have pos := mul_pos hq hf
  have b := mul_le_mul_of_nonneg_left (logCost (div_nonneg hp pos.le)) pos.le
  rw [log_div h.ne' pos.ne', log_mul hq.ne' hf.ne', mul_sub (q * f),
      mul_one, mul_div_cancel₀ p pos.ne', ← mul_assoc, mul_div_cancel₀ p pos.ne'] at b
  linarith

/-- Use f = 2 or f = 1/2 on an event and f = 1 elsewhere. -/
theorem tilt (p q f : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (hq : ∀ i, 0 < q i) (hf : ∀ i, 0 < f i)
    (mass : ∑ i, p i = ∑ i, q i) :
    (∑ i, p i * log (f i)) - ∑ i, q i * (f i - 1) ≤
      ∑ i, p i * (log (p i) - log (q i)) := by
  have b := sum_le_sum (s := univ) (fun i _ => tiltTerm (hp i) (hq i) (hf i))
  rw [sum_add_distrib, sum_sub_distrib, sum_sub_distrib, mass, sub_self, add_zero] at b
  exact b

theorem capTerm {x q L : ℝ} (hx : 0 ≤ x) (hq : q ≤ 1) (hl : 1 < L) :
    log L * (x * q - min x L * q) ≤ x * log x + 1 := by
  rcases le_total x L with h | h
  · rw [min_eq_left h, sub_self, mul_zero]
    linarith [logCost hx]
  · rw [min_eq_right h, ← sub_mul]
    have pl := lt_trans zero_lt_one hl
    have a := mul_le_mul_of_nonneg_left hq (sub_nonneg.mpr h)
    have b := mul_le_mul_of_nonneg_left (show (x - L)*q ≤ x by linarith) (log_pos hl).le
    have c := mul_le_mul_of_nonneg_left (log_le_log pl h) hx
    linarith

/-- W and its restricted matching J form the finite index. μ is the
    reference law, x its likelihood ratio, q the three-crossing coverage. -/
theorem cap (μ x q : ι → ℝ) {L : ℝ} (hl : 1 < L)
    (hμ : ∀ i, 0 ≤ μ i) (mass : ∑ i, μ i = 1)
    (hx : ∀ i, 0 ≤ x i) (hq : ∀ i, q i ≤ 1) :
    (∑ i, μ i * (x i * q i)) - (∑ i, μ i * (min (x i) L * q i)) ≤
      ((∑ i, μ i * (x i * log (x i))) + 1) / log L := by
  apply (le_div_iff₀ (log_pos hl)).mpr
  have b := sum_le_sum (s := univ) (fun i _ =>
    mul_le_mul_of_nonneg_left (capTerm (hx i) (hq i) hl) (hμ i))
  simp only [mul_add, mul_one, sum_add_distrib, mass, mul_sub, sum_sub_distrib] at b
  simp only [sub_mul, sum_mul]
  convert b using 1
  congr 1 <;> apply sum_congr rfl <;> intros <;> ring

/-- p₁, p₃, pₖ are true event masses, r the common reference mass,
    d the final k-edge entropy budget, a = log 2 and e the total leakage. -/
theorem compare (p₁ p₃ pₖ r d a e : ℝ)
    (ha : 0 < a) (hd : 0 ≤ d) (he : 0 ≤ e)
    (one : a*p₁ ≤ r + d) (three : r/2 - d ≤ a*p₃) (k : a*pₖ ≤ r + d)
    (rectangle : 31/32 * p₃ ≤ 1/4 * pₖ + e) :
    a * p₁ ≤ 7 * d + 5 * (a * e) := by
  linarith [mul_le_mul_of_nonneg_left rectangle ha.le, mul_nonneg ha.le he]

#print axioms MatchingCoverage.tilt
#print axioms MatchingCoverage.cap
#print axioms MatchingCoverage.compare

end MatchingCoverage
