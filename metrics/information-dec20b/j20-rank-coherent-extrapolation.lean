import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CoherentExtrapolation
open Finset

/-- Scalarized quotient lift. Each coordinate chooses its own norming test.
    The two signed inputs are the normalized Jordan parts with masses p and q. -/
theorem lifted (r : ℕ) (p q L d : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (a b z : ℕ → ℝ)
    (ha : ∀ i < r, |a i| ≤ L) (hb : ∀ i < r, |b i| ≤ L)
    (eval : ∀ i < r, z i = p*a i-q*b i)
    (lift : d ≤ ∑ i ∈ range r, z i) :
    d ≤ r*L*(p+q) := by
  have each : ∀ i ∈ range r, z i ≤ L*(p+q) := by
    intro i hi
    have hi' := mem_range.mp hi
    rw [eval i hi']
    have h₁ := mul_le_mul_of_nonneg_left (abs_le.mp (ha i hi')).2 hp
    have h₂ := mul_le_mul_of_nonneg_left (abs_le.mp (hb i hi')).1 hq
    linarith
  have h := le_trans lift (sum_le_sum each)
  rw [sum_const, card_range, nsmul_eq_mul, ← mul_assoc] at h
  exact h

/-- Reverse coefficient extraction. For a fixed target distance L, enumerate
    coefficients from the highest down to the target, using nested spaces. -/
theorem descending (x : ℕ → ℝ) (n : ℕ) (L : ℝ)
    (ineq : ∀ i ≤ n, x i ≤ L + ∑ j ∈ range i, x j) :
    x n ≤ 2^n * L := by
  have aux : ∀ i ≤ n, L + ∑ j ∈ range i, x j ≤ 2^i * L := by
    intro i
    induction i with
    | zero => intro _; simp
    | succ i ih =>
      intro hi
      rw [sum_range_succ, pow_succ]
      have ht := Nat.le_of_succ_le hi
      linarith only [ih ht, ineq i ht]
  exact (ineq n le_rfl).trans (aux n le_rfl)

/-- A two-index dual frame costs the product of the two norm sums. -/
theorem frame (m n : ℕ) (A B : ℕ → ℝ) (c : ℕ → ℕ → ℝ)
    (h : ∀ i < m, ∀ j < n, |c i j| ≤ A i * B j) :
    (∑ i ∈ range m, ∑ j ∈ range n, |c i j|) ≤
      (∑ i ∈ range m, A i) * ∑ j ∈ range n, B j := by
  rw [sum_mul]
  refine sum_le_sum (fun i hi => ?_)
  rw [mul_sum]
  exact sum_le_sum (fun j hj => h i (mem_range.mp hi) j (mem_range.mp hj))

#print axioms lifted
#print axioms descending
#print axioms frame
end CoherentExtrapolation
