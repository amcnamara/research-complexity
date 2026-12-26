import Std

namespace CollisionRate

/- All fractions in the rate calculation have the same denominator n.
   A tangent with parameter z/n is valid up to the smaller root of
   z² - 6nz + n² = 0. The proof only needs the sign test. -/

private theorem double (x : Int) : 2*x = x+x := by omega
private theorem triple (x : Int) : 3*x = x+x+x := by omega
private theorem six (x : Int) : 6*x = x+x+x+x+x+x := by omega

theorem supportingBound (n t w z : Int)
    (hz : 0 ≤ z) (hw : 0 ≤ w) (ht : 0 ≤ t) (fits : t+w ≤ n)
    (root : 0 ≤ n*n-6*(n*z)+z*z) :
    6*(n*z)-z*z ≤
      2*(z*(3*n-t-3*w)) + (n*w + t*(t+w)) := by
  have sq : 0 ≤ (t-z)*(t-z) := by
    rcases Int.le_total z t with h | h
    · exact Int.mul_nonneg (by omega) (by omega)
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have tz := Int.mul_nonneg ht hz
  by_cases h : 0 ≤ n+t-6*z
  · have p := Int.mul_nonneg h hw
    simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,
      double,triple,six] at sq p ⊢
    simp only [Int.mul_comm] at sq p ⊢
    omega
  · have p := Int.mul_nonneg (show 0 ≤ 6*z-(n+t) by omega)
        (show 0 ≤ n-t-w by omega)
    simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,
      double,triple,six] at p root ⊢
    simp only [Int.mul_comm] at p tz root ⊢
    omega

/- If the common description changes from a fully hidden role to
   disclosing one position, the exact witness on the curved part
   of the bound has w=0 and t=z. -/
theorem equalityPoint (n z : Int) :
    2*(z*(3*n-z)) + z*z = 6*(n*z)-z*z := by
  simp only [Int.mul_sub, Int.mul_add, Int.add_mul, double,triple,six]
  simp only [Int.mul_comm]
  omega

/- r is the posterior weight of frequent enable positions. w has
   no such position, t has a data position there. The combined loss
   not explained by rare hits or the small success threshold is x. -/
theorem missBound (n r t w x : Int) (tn : 0 ≤ t)
    (cap : r+t+w ≤ n) (miss : n*w + t*(n-r) ≤ x) :
    n*w + t*(t+w) ≤ x := by
  have h := Int.mul_le_mul_of_nonneg_left (show t+w ≤ n-r by omega) tn
  omega

/- Once the actual enable is reported, one jump covers both rank
   endpoints for every word, before the pair is known. -/
theorem offset (lo start finish delta u v : Int)
    (startBound : lo ≤ start) (endBound : finish ≤ lo + delta)
    (rise : u + delta ≤ v) :
    u ≤ start + (u-lo) ∧ finish + (u-lo) ≤ v := by omega

/- On a successful link in the joint coupling, the offset disappears.
   A retained window may have lost a number of its paired addresses. -/
theorem payment (e0 e1 b0 b1 u0 u1 d loss : Int)
    (rank : e0 + d ≤ e1+1+loss) (aux : b0 ≤ b1)
    (ends : 4*u0 + 4*(e1+b1) ≤ 4*u1 + 4*(e0+b0)+1) :
    4*d ≤ 4*(u1-u0)+4*loss+5 := by omega

#print axioms supportingBound
#print axioms equalityPoint
#print axioms missBound
#print axioms offset
#print axioms payment
end CollisionRate
