import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexLayers

/- A padding choice has common part c and two private parts of size
   2r - mt - c. The remaining space is 4r - (4m - 1)t. -/
theorem padding (r t m : ℕ) (hm : 1 ≤ m) (h : 2*m*t ≤ r)
    {c : ℕ} (hc : c = r - t ∨ c = r) :
    t ≤ r ∧ c ≤ 2*r - m*t ∧
    (4*m-1)*t + c + (2*r - m*t - c) + (2*r - m*t - c) ≤ 4*r := by
  rw [Nat.mul_assoc] at h
  have ht : t ≤ m*t := by simpa using Nat.mul_le_mul_right t hm
  have heq : (4*m-1)*t = 4*(m*t)-t := by
    rw [Nat.sub_mul, Nat.one_mul, Nat.mul_assoc]
  rw [heq]
  omega

theorem layers (r t : ℕ) (h : t ≤ r) :
    (r - t) + t * 0 = r - t ∧
    (r - t) + t * 1 = r ∧
    2*r - (r + t * 0) = r ∧
    2*r - (r + t * 1) = r - t := by
  simp only [Nat.mul_zero, Nat.mul_one]
  omega

/-- P is the marked fraction of a product, Q its fraction on the
    second layer, and U the mean after extending by zero. -/
theorem cross (P Q U e E : ℝ)
    (reverse : 3/4 * P - Q ≤ e)
    (forward : 3/4 * Q - U ≤ E) :
    9/16 * P - U ≤ E + 3/4 * e := by
  linarith

theorem bad (P U e E : ℝ) (he : 0 ≤ e) (hE : 0 ≤ E)
    (crossed : 9/16 * P - U ≤ E + 3/4 * e)
    (small : U ≤ P/4) : P ≤ 4*(E+e) := by
  linarith

/-- The lower endpoint slack is the upper slack plus the squared gap.
    Here u and v are expressed after division by the positive length
    and the price scale. -/
theorem endpoint (u v z : ℝ) (hu : 0 ≤ u) (diff : v - u = z^2) :
    z^2 ≤ v ∧ (z = 0 → u = v) := by
  constructor
  · linarith
  · intro hz
    subst z
    linarith

/-- The average support deficit at any exposed point is the same. -/
theorem mean_gap {I : Type*} [Fintype I] (weight h eval : I → ℝ)
    (meanSupport : ℝ) (exposed : ∑ i, weight i * eval i = meanSupport) :
    ∑ i, weight i * (h i - eval i) = (∑ i, weight i * h i) - meanSupport := by
  simp only [mul_sub, Finset.sum_sub_distrib, exposed]

/-- Removing tight slots does not change either sum. -/
theorem remove_tight {I : Type*} [Fintype I] [DecidableEq I]
    (coeff slack : I → ℝ) (M : Finset I) (tight : ∀ i ∈ M, slack i = 0) :
    ∑ i, (if i ∈ M then 0 else coeff i * slack i) =
    ∑ i, coeff i * slack i := by
  apply Finset.sum_congr rfl
  intro i _
  by_cases hi : i ∈ M
  · simp [hi, tight i hi]
  · simp [hi]

#print axioms padding
#print axioms layers
#print axioms cross
#print axioms bad
#print axioms endpoint
#print axioms mean_gap
#print axioms remove_tight
end ApexLayers
