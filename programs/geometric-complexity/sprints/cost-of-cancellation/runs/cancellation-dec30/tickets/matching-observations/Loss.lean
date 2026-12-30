import Std

namespace MatchingLoss

/-- The affine bit increments on 00,01,10,11 relative to the true increments
0,0,0,d. A positive price d selects odd local triples. Integer units can be
scaled. The surrounding proof for arbitrary real slopes uses the same sum. -/
theorem adverse (a b c d t : Int) (large : 4*t ≤ d) :
    t ≤ -a ∨ t ≤ a + c ∨ t ≤ a + b ∨ t ≤ d - (a+b+c) := by
  omega

/-- Old quadratic coordinates suffice for a loss of 0 only at one triple.
x, s, t are actual values. u, v, w are the requested values. -/
def penalty (x s t u v w : Bool) : Int :=
  let X : Int := x.toNat
  let S : Int := s.toNat
  let T : Int := t.toNat
  let A : Int := u.toNat
  let B : Int := v.toNat
  let C : Int := w.toNat
  1 + (1-A)*(B+C-1) + (2*A-1)*(B+C-1)*X +
    (1-A)*((1-2*B)*S + (1-2*C)*T) +
    (2*A-1)*((1-2*B)*(X*S) + (1-2*C)*(X*T))

theorem costs : ∀ x s t u v w : Bool,
    penalty x s t u v w =
    if x = u then ((xor s v).toNat : Int) + (xor t w).toNat else 1 := by decide

/-- Comparison of a perturbed matching to the baseline after flipping
bits on the agreeing triples. The unpaid cost is bounded by the charged
penalties on all other triples. -/
theorem upper (base shifted incumbent loss paid gain threshold : Int)
    (change : shifted = base + threshold - paid)
    (flip : base + gain ≤ incumbent)
    (partition : loss ≤ paid + gain) :
    shifted ≤ incumbent + threshold - loss := by
  omega

#print axioms adverse
#print axioms costs
#print axioms upper

end MatchingLoss
