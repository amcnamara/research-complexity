import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReceiverOnly

/-- At one fixed public seed, request and Bob word, b is the
unnormalized residual tape law and a the input/reply law. Integrating
the report indicator over Bob's residual tape leaves the same kernel
at every input, even if some entries vanish. -/
theorem residual {ι κ : Type} [Fintype ι] [Fintype κ]
    (b out : ι → ℝ) (a : κ → ℝ) (x : κ) :
    (∑ t, a x*b t*out t) * (∑ y, ∑ t, a y*b t) =
    (∑ t, a x*b t) * (∑ y, ∑ t, a y*b t*out t) := by
  simp only [mul_assoc, ← Finset.mul_sum, ← Finset.sum_mul]
  ring

/-- Independent payload coordinates before Alice's send, followed by
conditional subadditivity after it. -/
theorem payload {ι : Type} [Fintype ι] (p q : ι → ℝ) (h h' j : ℝ)
    (before : h = ∑ i, p i) (after : h' ≤ ∑ i, q i) (budget : h-h' ≤ j) :
    ∑ i, (p i-q i) ≤ j := by
  rw [Finset.sum_sub_distrib]
  linarith

/-- The same reverse cap covers all conditional information tests
for one chain, since first-record information telescopes. -/
theorem chain (c cost err : ℕ → ℝ) (m : ℕ)
    (bound : ∀ j < m, cost j ≤ c (j+1) - c j + err j) :
    ∑ j ∈ Finset.range m, cost j ≤
      c m - c 0 + ∑ j ∈ Finset.range m, err j := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    linarith only [ih (fun j hj => bound j (Nat.lt_succ_of_lt hj)), bound m (Nat.lt_succ_self m)]

#print axioms residual
#print axioms payload
#print axioms chain
end ReceiverOnly
