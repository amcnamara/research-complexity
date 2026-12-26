import Std

namespace SampledCorrection

/- Use eighth units for the two tests. The offset is fixed across the
   two sets of words, even when those sets come from different pairs. -/
theorem cut (a b z p q u v c y n : Int)
    (lo : u ≤ p) (hi : q ≤ v)
    (left : p ≤ a+y+c+1) (right : b+n+c ≤ q+1)
    (cap : a ≤ z) (room : v-u+2 < b-z) :
    n < u-z-c-1 ∧ u-z-c-1 ≤ y := by omega

theorem pay (a b p q c M W : Int) (ha : 0 ≤ a) (hb : b < M)
    (h : p ≤ W) (hq : 0 ≤ q) (off : c = 1-M) :
    p ≤ a+(W+M)+c ∧ b+c ≤ q := by omega

/- Short suffix of the ordinary occupancy window, including small z. -/
theorem narrow (z C D G h k : Nat) (wide : h+2*C+1 ≤ D)
    (live : h+C ≤ z) (cap : z < G)
    (l : z-C-h ≤ k) (r : k < z-C) :
    z+C < D+k ∧ D+k+C < D+z ∧ k+C < G ∧
    z-C-(z-C-h) = h ∧ k+C+1 ≤ z ∧ z ≤ k+C+h := by omega

theorem gap (h k osc : Nat) (budget : 2*osc+2*k+3 ≤ 2*h) :
    8*osc+2 < 8*(h-1-k) := by omega

/- After clearing probability denominators, each classifier error
   and every erased unit must be debited. -/
theorem debit (risk missed kept omitted loss : Nat)
    (erased : missed ≤ omitted)
    (paid : kept + omitted ≤ loss) (onTrial : risk ≤ kept+missed) :
    risk ≤ loss := by omega

#print axioms cut
#print axioms pay
#print axioms narrow
#print axioms gap
#print axioms debit
end SampledCorrection
