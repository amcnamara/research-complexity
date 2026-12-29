import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderAggregation

variable {I J : Type} [Fintype I] [Fintype J]

/-- A one-sided linear charge for orienting all comparisons in one class. -/
theorem drift (p f z : I → ℝ) (s : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hf : ∀ i, (f i)^2 ≤ 1)
    (unit : ∑ i, p i = 1) (var : ∑ i, p i * (z i)^2 = 2*s) :
    ∑ i, p i * (f i * z i) ≤ s/48 + 24 := by
  calc
    _ ≤ ∑ i, (p i * (z i)^2 * (1/96) + p i * 24) := by
      refine Finset.sum_le_sum fun i _ => ?_
      have h : f i * z i ≤ (z i)^2 * (1/96) + 24 := by
        nlinarith [sq_nonneg (z i - 48 * f i), hf i]
      convert mul_le_mul_of_nonneg_left h (hp i) using 1
      ring
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul, var, unit]; ring

/-- Each class has B groups including empty ones. H bounds the cost
    per cut and a the additional cost per eligible pair. -/
theorem combine (gain s bad : I → ℝ) (term size : I → J → ℝ) (E R H a : ℝ)
    (ha : 0 ≤ a) (total : ∑ i, s i = E)
    (loss : ∑ i, bad i ≤ E/8 + R)
    (split : ∀ i, gain i ≤ bad i + (∑ j, term i j) + (s i/48 + 24))
    (cover : ∀ i, ∑ j, size i j ≤ s i)
    (cut : ∀ i j, term i j ≤ H + size i j * a)
    (large : 1152 * (Fintype.card I : ℝ) ≤ E) :
    ∑ i, gain i ≤ E/6 + R + (Fintype.card I : ℝ) * (Fintype.card J * H) + E*a := by
  have step (i : I) :
      gain i ≤ bad i + (Fintype.card J * H + s i * a) + (s i * (1/48) + 24) := by
    have h := Finset.sum_le_sum (s := Finset.univ) (fun j _ => cut i j)
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
        ← Finset.sum_mul] at h
    linarith only [split i, h, mul_le_mul_of_nonneg_right (cover i) ha]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => step i)
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
    ← Finset.sum_mul, total] at h
  linarith only [h, large, loss]

/-- For t = 1/6 the expectation must pay at least E/12.
    The same weights are used for gains and costs even when orders differ. -/
theorem mixture (p g cost : I → ℝ) (E : ℝ)
    (hp : ∀ i, 0 ≤ p i) (unit : ∑ i, p i = 1)
    (cap : ∀ i, g i ≤ E/4 + cost i)
    (gap : E/3 ≤ ∑ i, p i * g i) :
    E/12 ≤ ∑ i, p i * cost i := by
  have h := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => mul_le_mul_of_nonneg_left (cap i) (hp i))
  simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, unit] at h
  linarith only [gap, h]

theorem tail (p : ℝ) (gap : 1/3 ≤ (1-p)*(1/4) + p*1) : 1/9 ≤ p := by
  linarith

#print axioms drift
#print axioms combine
#print axioms mixture
#print axioms tail
end OrderAggregation
