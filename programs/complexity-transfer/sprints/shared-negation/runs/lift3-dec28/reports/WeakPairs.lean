import Mathlib.Tactic

namespace LiftThree.WeakPairs

/-- The tolerated count is added after offsetting the veto bin. -/
theorem tolerate (a b q d j : ℕ)
    (lo : j * d ≤ b) (hi : b < (j+1)*d)
    (margin : a ≤ b + q ∨ b + q + d ≤ a) :
    q + (j+1)*d ≤ a ↔ b + q + d ≤ a := by
  rw [Nat.add_mul, Nat.one_mul] at hi ⊢
  omega

/-- The two conditional estimates in a fresh block telescope along
    the entire descent, including steps with negative expected change. -/
theorem charge (n : ℕ) (g e : ℝ) (x y b : ℕ → ℝ)
    (localBound : ∀ i, x i - y i ≤ e + b i - b (i+1))
    (top : b 0 ≤ g) (bot : 0 ≤ b n) :
    ∑ i ∈ Finset.range n, (x i - y i) ≤ n * e + g := by
  have aux (k : ℕ) :
      ∑ i ∈ Finset.range k, (x i - y i) ≤ k * e + b 0 - b k := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Finset.sum_range_succ]
      push_cast
      linarith [localBound k]
  linarith [aux n]

/-- The right branch or the entire left branch must be available.
    A zero request can always be met by the all-zero setting. -/
theorem branches (r l z : Bool) :
    (∃ a b : Bool, (a ^^ b) = true ∧ (a = true → r = true) ∧
      (b = true → l = true ∧ z = true)) ↔ (r || (l && z)) = true := by
  cases r <;> cases l <;> cases z <;> decide

/-- Ordered differences are indicators. If a complete threshold
    decomposition ends in a zero veto, only the first M-1 vetoes pay. -/
theorem lastFree (m : ℕ) (e d : ℝ) (x : ℕ → ℝ)
    (early : ∀ i < m, x i ≤ e+d) (last : x m ≤ e) :
    ∑ i ∈ Finset.range (m+1), x i ≤ (m+1:ℝ)*e + m*d := by
  have h := Finset.sum_le_sum (s := Finset.range m)
    (g := fun _ => e+d) (f := x) (fun i hi => early i (Finset.mem_range.mp hi))
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at h
  rw [Finset.sum_range_succ]
  linarith

#print axioms tolerate
#print axioms charge
#print axioms branches
#print axioms lastFree

end LiftThree.WeakPairs
