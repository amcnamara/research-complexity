import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ReviewShell
open Finset

-- Given the frame length and the unary field length, two selected
-- windows containing one point would have to come from the same r.
theorem sameSource (a : ℕ → ℕ) (mono : Monotone a)
    (r s k j b : ℕ) (field : k = j)
    (band : 2*k + 2*r + a r + b + 2 = 2*j + 2*s + a s + b + 2) : r = s := by
  rcases le_total r s with h | h
  · have t := mono h
    omega
  · have t := mono h
    omega

-- Points are (horizon exponent, argument). Select one of the two calls
-- for each failed length. Both endpoints of that call are included.
theorem charge (bad : Finset ℕ) (domain : Finset (ℕ × ℕ))
    (points : ℕ → Finset (ℕ × ℕ)) (band field : ℕ × ℕ → ℕ)
    (k a : ℕ → ℕ) (b : ℕ) (mono : Monotone a)
    (inside : ∀ r ∈ bad, points r ⊆ domain)
    (decode : ∀ r ∈ bad, ∀ x ∈ points r,
      field x = k r ∧ band x = 2*k r + 2*r + a r + b + 2)
    (mass : ℕ × ℕ → ℝ) (t : ℝ) (pos : ∀ x ∈ domain, 0 ≤ mass x)
    (fail : ∀ r ∈ bad, t ≤ ∑ x ∈ points r, mass x) :
    (bad.card : ℝ) * t ≤ ∑ x ∈ domain, mass x := by
  have disj : (bad : Set ℕ).PairwiseDisjoint points := by
    intro r hr s hs ne
    refine disjoint_left.mpr ?_
    intro x hx hy
    obtain ⟨f, g⟩ := decode r hr x hx
    obtain ⟨i, j⟩ := decode s hs x hy
    exact ne (sameSource a mono r s (k r) (k s) b (f.symm.trans i) (g.symm.trans j))
  have sub : bad.biUnion points ⊆ domain := by
    intro x hx
    obtain ⟨r, hr, he⟩ := mem_biUnion.mp hx
    exact inside r hr he
  calc
    _ = ∑ _r ∈ bad, t := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ r ∈ bad, ∑ x ∈ points r, mass x := sum_le_sum fail
    _ = ∑ x ∈ bad.biUnion points, mass x := (sum_biUnion disj).symm
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg sub (fun x hx _ => pos x hx)

-- The capacity majorant halves after two increments of the deadline
-- exponent. The two nonnegative final terms pay for an arbitrary cutoff.
theorem tailTwo (u : ℕ → ℝ) (step : ∀ i, 2*u (i+2) ≤ u i) (n : ℕ) :
    (∑ i ∈ range n, u i) + 2*u n + 2*u (n+1) ≤ 2*u 0 + 2*u 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ]
    change (∑ i ∈ range n, u i) + u n + 2*u (n+1) + 2*u (n+2) ≤ _
    linarith only [ih, step n]

-- For each description start at its own first unsolved exponent.
-- Actual entries can be zero for holes and truncated bands.
theorem column (bad tables : Finset ℕ) (n : ℕ)
    (loss : ℕ → ℕ → ℕ → ℝ) (u : ℕ → ℕ → ℝ) (cap : ℕ → ℝ)
    (inside : ∀ r ∈ bad, ∀ e ∈ tables, ∀ i ∈ range n, loss r e i ≤ u e i)
    (pos : ∀ e ∈ tables, ∀ i, 0 ≤ u e i)
    (init : ∀ e ∈ tables, u e 0 ≤ cap e ∧ u e 1 ≤ cap e)
    (half : ∀ e ∈ tables, ∀ i, 2*u e (i+2) ≤ u e i) :
    (∑ r ∈ bad, ∑ e ∈ tables, ∑ i ∈ range n, loss r e i)
      ≤ (bad.card : ℝ) * ∑ e ∈ tables, 4*cap e := by
  rw [← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun r hr => sum_le_sum fun e he => ?_
  refine (sum_le_sum (inside r hr e he)).trans ?_
  obtain ⟨first, second⟩ := init e he
  linarith only [first, second, tailTwo (u e) (half e he) n, pos e he n, pos e he (n+1)]

#print axioms sameSource
#print axioms charge
#print axioms tailTwo
#print axioms column
end ReviewShell
