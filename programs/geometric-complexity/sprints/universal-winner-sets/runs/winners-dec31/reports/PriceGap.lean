import Std

/-! The exclusion and two-sign tests from the launch report.
    Statements over integers, hence also over common-denominator rational data. -/
namespace WinnerPriceGap

/-- t scales the unique-winner direction. Each rival loses at least one.
The scaled error bound includes all the other coordinates. -/
theorem excludes (D t score : Int) (hd : 1 ≤ D) (ht : 0 < t)
    (budget : (D+1) * score ≤ -(D+1) * t + D * t) : score < 0 := by
  have h : (D+1) * score < 0 := by
    rw [Int.neg_mul, Int.add_mul D 1 t, Int.one_mul] at budget
    omega
  apply Decidable.byContradiction
  intro hn
  have h' := Int.mul_nonneg (show 0 ≤ D+1 by omega) (show 0 ≤ score by omega)
  omega

/-- With a one-unit directional gap, at least one orientation breaks equality. -/
theorem either_sign (r q : Int) : r - 1 ≠ q ∨ r ≠ q - 1 := by omega

#print axioms excludes
#print axioms either_sign
end WinnerPriceGap
