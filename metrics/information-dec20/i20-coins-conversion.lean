import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ReportConversion

/-- At a fixed input and report, w is the encoder atom, d its
marginal response. The observed output mass o dominates w*d.
The reciprocal atom is split between seed S and price L.
K is the output likelihood cutoff. -/
theorem cover {w d o b S L K : ℝ}
    (hd : 0 ≤ d) (hSL : 0 ≤ S*L)
    (atom : 1 ≤ S*L*w) (part : w*d ≤ o) (clip : o ≤ K*b) :
    d ≤ S*L*K*b := by
  linarith [mul_le_mul_of_nonneg_right atom hd,
            mul_le_mul_of_nonneg_left (part.trans clip) hSL]

/-- The stratum mass alpha cancels the normalization cost of the
exponential race. M is the label count and G is the safety factor. -/
theorem matchBudget {alpha fail p q M G : ℝ}
    (hm : 0 < M*q) (race : alpha*fail*(M*q) ≤ p)
    (test : p*G ≤ M*q) (hg : 0 ≤ G) : alpha*fail*G ≤ 1 := by
  apply le_of_mul_le_mul_right _ hm
  linarith [mul_le_mul_of_nonneg_right race hg]

/-- Control the retained table variance by its first moment,
including density rows where that moment exceeds the target. -/
theorem variance {mean moment B cap N e : ℝ}
    (hb : 0 ≤ B*mean)
    (raw : moment ≤ cap*B*mean) (budget : cap ≤ N*e^2) :
    moment-mean^2 ≤ N*e^2*B*mean := by
  linarith [mul_le_mul_of_nonneg_right budget hb, sq_nonneg mean]

#print axioms cover
#print axioms matchBudget
#print axioms variance
end ReportConversion
