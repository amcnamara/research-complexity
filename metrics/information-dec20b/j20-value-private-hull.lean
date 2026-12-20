import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace PrivateHull

/-- The one-step orthogonality estimate at any transcript prefix. -/
theorem conditional {ι : Type*} (s : Finset ι) (p d : ι → ℝ)
    (a b m : ℝ) (h : ∑ i ∈ s, p i = 1)
    (hz : ∑ i ∈ s, p i * d i = 0)
    (hv : ∑ i ∈ s, p i * d i ^ 2 ≤ m ^ 2) :
    ∑ i ∈ s, p i * (a + d i * b)^2 ≤ a^2 + m^2*b^2 := by
  have he : (∑ i ∈ s, p i * (a + d i * b)^2) =
      (∑ i ∈ s, p i)*a^2 + (∑ i ∈ s, p i * d i)*(2*a*b)
        + (∑ i ∈ s, p i * d i^2)*b^2 := by
    simp only [Finset.sum_mul, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intros
    ring
  rw [he, h, hz]
  linarith [mul_le_mul_of_nonneg_right hv (sq_nonneg b)]

/-- Binomial second-moment recursion for shifted coefficient lists. -/
def budget (m : ℝ) (c : ℕ → ℝ) : ℕ → ℝ
  | 0 => c 0 ^ 2
  | n+1 => budget m c n + m^2 * budget m (fun j => c (j+1)) n

theorem geometric (m a r : ℝ) (n : ℕ) (c : ℕ → ℝ)
    (hc : ∀ j, c j ^ 2 ≤ a * r ^ j) :
    budget m c n ≤ a * (1+m^2*r)^n := by
  induction n generalizing c a with
  | zero => simpa [budget] using hc 0
  | succ n ih =>
    have hs : ∀ j, c (j+1)^2 ≤ a*r*r^j := by
      intro j
      rw [mul_assoc, mul_comm r]
      simpa [pow_succ] using hc (j+1)
    have hu := ih a c hc
    have hv := ih (a*r) (fun j => c (j+1)) hs
    rw [budget, pow_succ _ n]
    linarith [mul_le_mul_of_nonneg_left hv (sq_nonneg m)]

/-- Two different coordinates in a single averaged group. -/
theorem pair (u v t : ℝ) :
    u*v + t*(0-u*v) = u*v*(1-t) := by ring

theorem overlap (t : ℝ) (hl : t ≤ 1) (j : ℕ) :
    1-(1-t)^j ≤ j*t := by
  induction j with
  | zero => simp
  | succ j ih =>
    have hh := mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr hl)
    rw [pow_succ, Nat.cast_succ]
    nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) j) (sq_nonneg t)]

#print axioms conditional
#print axioms geometric
#print axioms pair
#print axioms overlap
end PrivateHull
