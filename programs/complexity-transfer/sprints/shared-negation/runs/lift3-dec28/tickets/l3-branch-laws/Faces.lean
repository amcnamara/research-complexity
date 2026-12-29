import Mathlib.Tactic

namespace LiftThree.Guard.Faces

/-- The cut, the loss of exceptional edges and the remaining choices. -/
theorem hazard (mass forced terminals edges lost used choices c : ℝ)
    (hcut : mass / 3 ≤ forced + terminals + lost)
    (hlost : lost ≤ mass / 10) (hforced : 0 ≤ forced)
    (hdouble : terminals ≤ 2 * edges) (hused : used ≤ mass / 1000)
    (hm : 0 ≤ mass) (hprice : 2 * choices * c ≤ 3 * mass / 100) :
    2 * choices * c ≤ forced + edges - used := by
  linarith

/-- Conditional on a hit, certify the visit bound with any initial
    segment of length k and a geometrically decaying remaining majorant. -/
theorem visits (v y : ℕ → ℝ) (c : ℝ) (k n : ℕ)
    (hc : 0 ≤ c) (hone : ∀ j, v j ≤ 1)
    (hdom : ∀ j, v (k+j) ≤ y j)
    (hstart : y 0 ≤ 1) (hlast : 0 ≤ y n)
    (hstep : ∀ j, y (j+1) ≤ (1-c) * y j) :
    c * (∑ j ∈ Finset.range (k+n), v j) ≤ c * k + 1 := by
  have first : (∑ j ∈ Finset.range k, v j) ≤ (k : ℝ) := by
    simpa using Finset.sum_le_sum (s := Finset.range k) (fun j _ => hone j)
  have tails : ∀ m : ℕ, c * (∑ j ∈ Finset.range m, v (k+j)) ≤ y 0 - y m := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Finset.sum_range_succ, mul_add]
      linarith [mul_le_mul_of_nonneg_left (hdom m) hc, hstep m]
  rw [Finset.sum_range_add, mul_add]
  linarith [tails n, mul_le_mul_of_nonneg_left first hc]

/-- On a decreasing chain, if the veto count ties, every later hit
    was already a hit. No nesting between different candidates is used. -/
theorem sameLevel {ι : Type} [Fintype ι] (a b a' b' : ι → ℕ)
    (ha : ∀ j, a' j ≤ a j) (hb : ∀ j, b' j ≤ b j)
    (tie : ∑ j, b j = ∑ j, b' j)
    (j : ι) (hit : b' j < a' j) : b j < a j := by
  by_contra! h
  have gt : ∑ i, b' i < ∑ i, b i := by
    apply Finset.sum_lt_sum (fun i _ => hb i)
    exact ⟨j, Finset.mem_univ j, hit.trans_le ((ha j).trans h)⟩
  exact (lt_irrefl _ (tie ▸ gt : (∑ i, b' i) < ∑ i, b' i))

#print axioms hazard
#print axioms visits
#print axioms sameLevel

end LiftThree.Guard.Faces
