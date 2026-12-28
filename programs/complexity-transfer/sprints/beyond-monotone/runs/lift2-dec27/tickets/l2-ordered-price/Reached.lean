/-! Scores are scaled so that the two adjacent bin endpoints are
    l and l+2*d. Strictness on the negative side is part of the conclusion. -/
namespace Reached

theorem outside (p q l d : Nat) (hd : 0 < d)
    (lo : l ≤ q) (hi : q ≤ l + 2*d) :
    (q + 2*d ≤ p → l+d ≤ p) ∧ (p + 2*d ≤ q → p < l+d) := by
  omega

theorem middle (p q lo hi d : Nat) (hd : 0 < d)
    (lower : lo ≤ q) (upper : q ≤ hi) :
    (q + 2*d ≤ p → lo+d ≤ p) ∧ (p + 2*d ≤ q → p+d < hi) := by
  omega

/-- When thresholds outside the center are selected, both scores are
    on an outside layer. The middle two frontiers are decided by the cut. -/
theorem answer (below above cut middleLabel lowerResult upperResult : Bool)
    (disjoint : below = true → above = false)
    (mid : below = false → above = false → cut = middleLabel) :
    ((below && lowerResult) || (above && upperResult) ||
     ((!below && !above) && cut)) =
      (if below then lowerResult else if above then upperResult else middleLabel) := by
  cases below <;> cases above <;> simp_all

#print axioms outside
#print axioms middle
#print axioms answer
end Reached
