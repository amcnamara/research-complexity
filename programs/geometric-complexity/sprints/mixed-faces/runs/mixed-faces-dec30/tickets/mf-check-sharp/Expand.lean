import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Append every required row to an independent random subset. A finite
    change of measure bounds the cost of this operation from below. -/
namespace Sharp
open Finset

variable {W R : Type} [Fintype W] [Fintype R]

/-- For each word w, p w is its law on enlarged subsets, q is the reference law.
    cost w is minus the log probability of drawing all required rows.
    penalty r is the price in the span bound for the size of subset r. -/
theorem enlarge (p : W → R → ℝ) (q : R → ℝ) (cost : W → ℝ) (penalty : R → ℝ)
    (C : ℝ) (covers : W → R → Prop) [∀ w r, Decidable (covers w r)]
    (hp : ∀ w r, 0 ≤ p w r) (norm : ∀ w, ∑ r, p w r = 1)
    (hq : ∀ r, 0 ≤ q r) (total : ∑ r, q r = 1)
    (change : ∀ w r, p w r * Real.exp (-cost w) = if covers w r then q r else 0)
    (capacity : ∀ r, ((univ.filter fun w => covers w r).card : ℝ) *
      Real.exp (C - penalty r) ≤ Fintype.card W) :
    (Fintype.card W : ℝ) * C ≤ ∑ w, (cost w + ∑ r, p w r * penalty r) := by
  let f (w : W) (r : R) := p w r * ((C + 1 - cost w) - penalty r)
  have key (w : W) (r : R) : f w r ≤
      if covers w r then q r * Real.exp (C - penalty r) else 0 := by
    calc
      _ ≤ p w r * Real.exp (-cost w + (C - penalty r)) :=
        mul_le_mul_of_nonneg_left (by
          linarith [Real.add_one_le_exp (-cost w + (C - penalty r))]) (hp w r)
      _ = _ := by rw [Real.exp_add, ← mul_assoc, change, ite_mul, zero_mul]
  have upper (r : R) : (∑ w, f w r) ≤ q r * Fintype.card W := by
    apply (sum_le_sum fun w _ => key w r).trans
    rw [← sum_filter, sum_const, nsmul_eq_mul, mul_left_comm]
    exact mul_le_mul_of_nonneg_left (capacity r) (hq r)
  have eval (w : W) : (∑ r, f w r) = C + 1 - (cost w + ∑ r, p w r * penalty r) := by
    simp only [f, mul_sub_left_distrib]
    rw [sum_sub_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, norm]
    ring
  have h := sum_le_sum (s := univ) fun r _ => upper r
  rw [sum_comm, ← sum_mul, total, one_mul] at h
  simp_rw [eval] at h
  rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul] at h
  linarith

/-- Put t = sqrt(c / ρ) in the rare-row case. The expected size charge
    divided by c is at most 1 + ρ. The log charge is -2 log t. -/
theorem rare (t ρ : ℝ) (ht : 0 < t) :
    t * (1 + ρ - 2 * Real.log t) ≤ 2 * Real.exp ((ρ - 1) / 2) := by
  have h := mul_le_mul_of_nonneg_right
    (Real.add_one_le_exp ((ρ - 1) / 2 - Real.log t)) ht.le
  rw [Real.exp_sub, Real.exp_log ht, div_mul_cancel₀ _ ht.ne'] at h
  linarith

#print axioms enlarge
#print axioms rare
end Sharp
