import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace TripleAgreement

theorem entropy {x z h e : ℝ}
    (sum : 1-x+1-z ≤ 2/3+e) (hx : x ≤ 2/3+h/3+e) :
    z ≥ 2/3-h/3-2*e := by
  linarith

theorem distance {a b c : ℝ}
    (ha : a ≤ 1/16384) (hb : b^2 ≤ 7/20480) (hc : c^2 ≤ 7/10240) :
    a+b+c < 1/20 := by
  have b' : b ≤ 19/1000 := by nlinarith
  have c' : c ≤ 27/1000 := by nlinarith
  linarith

theorem contradiction {cost x e : ℝ}
    (lo : 7/10-e ≤ cost) (hi : cost ≤ x)
    (hx : x ≤ 2/3+1/3072+e) : 1/100 < e := by
  linarith

#print axioms entropy
#print axioms distance
#print axioms contradiction
end TripleAgreement
