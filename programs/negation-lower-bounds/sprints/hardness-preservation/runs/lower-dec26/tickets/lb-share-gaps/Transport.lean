import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Rat.Cast.Order

/-!
Mass bound for the signed coefficient of a divided difference after
refinement, and consistency of moving count and incidence polynomials.
The knot identity and its correspondence to polynomials are hand inputs.
-/
namespace PinTransport

/-- The two coefficients in one refinement add to one. -/
theorem convex_step {a t b x y z : ℚ}
    (l : a < t) (r : t < b) (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1)
    (split : (b-a)*z = (b-t)*x + (t-a)*y) :
    0 ≤ z ∧ z ≤ 1 := by
  have p : 0 < b-a := by linarith
  have u : 0 ≤ b-t := by linarith
  have v : 0 ≤ t-a := by linarith
  constructor
  · apply nonneg_of_mul_nonneg_right _ p
    rw [split]
    exact add_nonneg (mul_nonneg u hx.1) (mul_nonneg v hy.1)
  · apply le_of_mul_le_mul_left _ p
    rw [split, mul_one]
    linarith [mul_le_mul_of_nonneg_left hx.2 u, mul_le_mul_of_nonneg_left hy.2 v]

/-- Evaluate a fixed coefficient at every knot set, normalized to a
unit mass at each consecutive set. 'span' is the outer knot difference. -/
theorem normalized {I : Type*} (span : I → ℕ) (val : I → ℚ) (q : ℕ)
    (base : ∀ i, span i ≤ q → val i = 0 ∨ val i = 1)
    (split : ∀ i, q < span i → ∃ j k : I, span j < span i ∧ span k < span i ∧
        ∃ a t b : ℚ, a < t ∧ t < b ∧
          (b-a)*val i = (b-t)*val j + (t-a)*val k) :
    ∀ i, 0 ≤ val i ∧ val i ≤ 1 := by
  intro i
  induction i using WellFounded.induction (measure span).wf with
  | h i ih =>
    by_cases hi : span i ≤ q
    · rcases base i hi with h | h <;> simp [h]
    obtain ⟨j, k, hj, hk, a, t, b, l, r, eq⟩ := split i (lt_of_not_ge hi)
    exact convex_step l r (ih j hj) (ih k hk) eq

/-- After taking out a constant tree layer, the third statistic must
pay h times that count on the tree and the remainder on the graph. -/
theorem remove (j h d m y c : ℤ) (hy : y = j*d - m) :
    y - h*c = j*(d-c) - (m - (j-h)*c) := by
  rw [hy]
  ring

/-- Cumulative crossings with zero pivotal error determine a prefix
sum for the moment. The same argument applies at the other end. -/
theorem moment {q : ℤ} (d m : ℕ → ℤ) (atZero : m 0 = 0)
    (step : ∀ j, m (j+1) + m j = q * d j) (s : ℕ) :
    m s = (-1 : ℤ)^(s+1) * q * ∑ j ∈ Finset.range s, (-1 : ℤ)^j * d j := by
  induction s with
  | zero => simp [atZero]
  | succ s ih =>
    rw [Finset.sum_range_succ, show m (s+1) = q*d s - m s by linarith [step s], ih]
    have id : ((-1 : ℤ)^s)^2 = 1 := by rw [← pow_mul, Nat.mul_comm, pow_mul]; simp
    rw [pow_succ, pow_succ, pow_succ]
    linear_combination -(q*d s)*id

#print axioms convex_step
#print axioms normalized
#print axioms remove
#print axioms moment
end PinTransport
