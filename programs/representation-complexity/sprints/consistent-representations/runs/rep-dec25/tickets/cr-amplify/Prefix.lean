import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-!
Finite part of the rooted argument. Index the factors in reverse reveal
order, so the next step with i+1 copies still to read uses factor i.
History may store all exterior variables as well as the prefix. No
normalization or division at a prefix of zero candidate mass.
-/

namespace Prefix
open Finset

variable {X H Z : Type*} [Fintype X] [Fintype Z]

def evaluate (child : H → X → H) (weight : ℕ → H → X → ℝ)
    (terminal : H → ℝ) : ℕ → H → ℝ
  | 0, h => terminal h
  | i + 1, h => ∑ x, weight i h x * evaluate child weight terminal i (child h x)

/-- N is the norm of the amplitude remaining at a history. The premise
at a node is exactly the unnormalized rooted affinity bound. -/
theorem suffix (child : H → X → H) (weight : ℕ → H → X → ℝ)
    (terminal : H → ℝ) (N : ℕ → H → ℝ) (a : ℕ → ℝ)
    (ha : ∀ i, 0 ≤ a i) (base : ∀ h, |terminal h| ≤ N 0 h)
    (n : ℕ) (localBound : ∀ i < n, ∀ h,
      (∑ x, |weight i h x| * N i (child h x)) ≤ a i * N (i+1) h) (h : H) :
    |evaluate child weight terminal n h| ≤ (∏ i ∈ range n, a i) * N n h := by
  induction n generalizing h with
  | zero => simpa [evaluate] using base h
  | succ n ih =>
    let b := ∏ i ∈ range n, a i
    have hb : 0 ≤ b := prod_nonneg fun i _ => ha i
    have prev := ih (fun i hi => localBound i (Nat.lt_succ_of_lt hi))
    rw [evaluate, prod_range_succ, mul_assoc]
    refine (abs_sum_le_sum_abs _ _).trans ?_
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (localBound n (Nat.lt_succ_self n) h) hb)
    rw [mul_sum]
    apply sum_le_sum
    intro x _
    rw [abs_mul, mul_left_comm b]
    exact mul_le_mul_of_nonneg_left (prev (child h x)) (abs_nonneg _)

/-- Exterior fibers may have arbitrary, even vanishing, candidate norms.
The target's squared weights, not the candidate's, average the losses. -/
theorem control (t g N b : Z → ℝ) (ht : ∀ z, 0 ≤ t z)
    (hf : ∀ z, |g z| ≤ b z * N z) (mass : ∑ z, N z ^ 2 ≤ 1) :
    (∑ z, t z * g z)^2 ≤ ∑ z, t z ^ 2 * b z ^ 2 := by
  have first : |∑ z, t z * g z| ≤ ∑ z, t z * b z * N z := by
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun z _ => ?_)
    rw [abs_mul, abs_of_nonneg (ht z), mul_assoc]
    exact mul_le_mul_of_nonneg_left (hf z) (ht z)
  have cs := sum_mul_sq_le_sq_mul_sq univ (fun z => t z * b z) N
  have last := mul_le_mul_of_nonneg_left mass
    (sum_nonneg (s := univ) fun z _ => sq_nonneg (t z * b z))
  have sq := pow_le_pow_left₀ (abs_nonneg _) first 2
  rw [sq_abs] at sq
  simpa only [mul_one, mul_pow] using sq.trans (cs.trans last)

#print axioms suffix
#print axioms control
end Prefix
