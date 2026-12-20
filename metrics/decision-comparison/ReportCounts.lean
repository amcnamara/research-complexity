import Std

namespace ReportCounts

/- p_j counts draws on which j singleton reports fire. Divide all counts
   by their total to read these lemmas as rational probability bounds.
   bal says the expected number of reports is one. -/

theorem three (p0 p1 p2 p3 : Nat)
    (bal : p1 + 2*p2 + 3*p3 = p0 + p1 + p2 + p3) :
    2*p2 ≤ p0 + p1 + p2 + p3 := by
  omega

theorem four (p0 p1 p2 p3 p4 : Nat)
    (bal : p1 + 2*p2 + 3*p3 + 4*p4 = p0 + p1 + p2 + p3 + p4) :
    2*(p2 + p3) ≤ p0 + p1 + p2 + p3 + p4 := by
  omega

theorem fourEquality (p0 p1 p2 p3 p4 : Nat)
    (bal : p1 + 2*p2 + 3*p3 + 4*p4 = p0 + p1 + p2 + p3 + p4)
    (tight : 2*(p2 + p3) = p0 + p1 + p2 + p3 + p4) :
    p1 = 0 ∧ p3 = 0 ∧ p4 = 0 ∧ p0 = p2 := by
  omega

#print axioms three
#print axioms four
#print axioms fourEquality
end ReportCounts
