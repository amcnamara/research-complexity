import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace TableSurvival
open Finset

/-- The mask may depend arbitrarily on both the comparison seed and the
    pattern. win and bad are their conditional acceptance and failure
    probabilities. Only the patterns are uniform at fixed seed. -/
theorem transfer {Ω Γ : Type} [DecidableEq Γ]
    (seeds : Finset Ω) (patterns : Finset Γ) (p : Ω → ℝ)
    (win bad : Ω → Γ → ℝ) (active : Ω → ℝ) (served : Ω → Finset Γ)
    (cap : ℕ) (hp : ∀ w ∈ seeds, 0 ≤ p w) (hn : ∑ w ∈ seeds, p w = 1)
    (hcap : ∀ w ∈ seeds, (served w).card ≤ cap)
    (ha : ∀ w ∈ seeds, 0 ≤ active w)
    (hb : ∀ w ∈ seeds, ∀ t ∈ patterns, 0 ≤ bad w t)
    (hw : ∀ w ∈ seeds, ∀ t ∈ patterns, win w t ≤ 1)
    (hit : ∀ w ∈ seeds, ∀ t ∈ patterns, t ∉ served w →
      win w t ≤ active w + bad w t) :
    (∑ w ∈ seeds, p w * ∑ t ∈ patterns, win w t) ≤
      (patterns.card : ℝ) * (∑ w ∈ seeds, p w * active w) +
      (∑ w ∈ seeds, p w * ∑ t ∈ patterns, bad w t) + cap := by
  have bound (w : Ω) (hw' : w ∈ seeds) :
      (∑ t ∈ patterns, win w t) ≤
        (patterns.card : ℝ) * active w + (∑ t ∈ patterns, bad w t) + cap := by
    calc
      _ ≤ ∑ t ∈ patterns, (active w + bad w t + if t ∈ served w then (1:ℝ) else 0) := by
        apply sum_le_sum
        intro t ht
        split
        · exact le_add_of_nonneg_of_le (add_nonneg (ha _ hw') (hb w hw' t ht)) (hw w hw' t ht)
        · rw [add_zero]
          exact hit w hw' t ht (by assumption)
      _ ≤ _ := by
        rw [sum_add_distrib, sum_add_distrib, ← sum_filter, sum_const, sum_const]
        have sub : (patterns.filter (· ∈ served w)).card ≤ cap := by
          apply le_trans _ (hcap w hw')
          exact card_le_card (fun _ h => (mem_filter.mp h).2)
        simp only [nsmul_eq_mul, mul_one]
        exact add_le_add le_rfl (Nat.cast_le.mpr sub)
  calc
    _ ≤ ∑ w ∈ seeds, p w *
        ((patterns.card : ℝ) * active w + (∑ t ∈ patterns, bad w t) + cap) :=
          sum_le_sum (fun w h => mul_le_mul_of_nonneg_left (bound w h) (hp w h))
    _ = _ := by
      simp only [mul_add, sum_add_distrib]
      rw [← sum_mul, hn, one_mul, mul_sum]
      simp only [mul_left_comm (patterns.card : ℝ)]

/-- One Bernoulli step used in the later-weight guard. -/
theorem guardStep (p a b c d : ℝ) (hp : 0 ≤ p) (hq : p ≤ 1)
    (h : b ≤ a) (k : d ≤ c) :
    ((1-p)*a+p*b) * ((1-p)*c+p*d) ≤ (1-p)*(a*c)+p*(b*d) := by
  have nn := mul_nonneg (mul_nonneg hp (sub_nonneg.mpr hq))
    (mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr k))
  linarith only [nn]

#print axioms transfer
#print axioms guardStep
end TableSurvival
