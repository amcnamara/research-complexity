import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace AddressMass

open Finset

/-- After equating the totals on the two sides, equality of the two
    bit-marginal discrepancies makes every changed bit carry the joint mass. -/
theorem twoBits {x y v w a b p : ℝ} (first : x ≠ y) (second : v ≠ w)
    (hx : x * p - x * a = y * p - y * a)
    (hv : v * p - v * b = w * p - w * b) : a = b := by
  have one : (x-y) * (p-a) = 0 := by linarith
  have two : (v-w) * (p-b) = 0 := by linarith
  have ha := (mul_eq_zero.mp one).resolve_left (sub_ne_zero.mpr first)
  have hb := (mul_eq_zero.mp two).resolve_left (sub_ne_zero.mpr second)
  linarith

/-- Apply within one input coordinate. Weights are radix powers.
    A different digit word has different weighted sum. The hypothesis
    'native' is the equality read off the register cross prices. -/
theorem changed {I : Type} [Fintype I] (x y mass weight : I → ℝ)
    (code : ∑ j, weight j * (x j - y j) ≠ 0)
    (native : ∑ j, weight j * (x j - y j) * mass j = 0)
    (joint : ∀ i j, x i ≠ y i → x j ≠ y j → mass i = mass j)
    (i : I) (diff : x i ≠ y i) : mass i = 0 := by
  have hz : (∑ j, weight j * (x j - y j)) * mass i = 0 := by
    rw [sum_mul, ← native]
    apply sum_congr rfl
    intro j _
    by_cases h : x j = y j
    · simp [h]
    · rw [joint i j diff h]
  exact (mul_eq_zero.mp hz).resolve_left code

/-- An address change with equal weighted and unweighted sums forces
    both sign pairs to have zero coefficients. -/
theorem address {p q a b c d : ℝ} (diff : p ≠ q)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (total : a+b = c+d) (weighted : p*(a+b) = q*(c+d)) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  rw [← total] at weighted
  have h : (p-q)*(a+b) = 0 := by rw [sub_mul, weighted, sub_self]
  have zero := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr diff)
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

#print axioms twoBits
#print axioms changed
#print axioms address
end AddressMass
