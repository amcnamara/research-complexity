import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

open Finset Real
namespace GramMix

/-- Transfer divergence through a reference mixture by its second moment.
The last argument z is the normalizer of the squared density. -/
theorem second {I : Type*} [Fintype I] (m q p : I → ℝ) (z : ℝ)
    (hm : ∀ i, 0 < m i) (hq : ∀ i, 0 < q i) (hp : ∀ i, 0 < p i)
    (mass : ∑ i, m i = 1) (hz : 0 < z) (norm : ∑ i, q i ^ 2 / p i = z) :
    ∑ i, m i * log (m i / p i) ≤ 2 * (∑ i, m i * log (m i / q i)) + log z := by
  have each (i : I) :
      m i * log (m i / p i) - 2 * (m i * log (m i / q i)) - m i * log z ≤
        q i ^ 2 / p i / z - m i := by
    have h := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos (div_pos (div_pos (pow_pos (hq i) 2)
        (hp i)) hz) (hm i))) (hm i).le
    have mi := (hm i).ne'
    have qi := (hq i).ne'
    have pi := (hp i).ne'
    have zn := hz.ne'
    rw [log_div (div_ne_zero (div_ne_zero (pow_ne_zero 2 qi) pi) zn) mi,
        log_div (div_ne_zero (pow_ne_zero 2 qi) pi) zn,
        log_div (pow_ne_zero 2 qi) pi, log_pow, mul_sub (m i) (_ / m i),
        mul_div_cancel₀ _ mi] at h
    rw [log_div mi pi, log_div mi qi]
    norm_num at h
    linarith
  have h := sum_le_sum (s := univ) fun i _ => each i
  simp only [sum_sub_distrib, ← mul_sum, ← sum_mul, mass, one_mul] at h
  have eq : (∑ i, q i ^ 2 / p i / z) = 1 := by
    simp_rw [div_eq_mul_inv (_ / p _) z, ← sum_mul]
    rw [norm, mul_inv_cancel₀ hz.ne']
  rw [eq] at h
  linarith

#print axioms second
end GramMix
