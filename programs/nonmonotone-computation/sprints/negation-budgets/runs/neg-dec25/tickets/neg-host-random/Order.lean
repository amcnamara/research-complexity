import Std

namespace HostOrder

/- Pair before/middle. A simultaneous success costs one on a clean
   pair, and monotonicity gives a nonnegative cost even on a failure. -/
theorem charge (r s t : Nat) (first second : Bool)
    (rs : r ≤ s) (st : s ≤ t) (fall : first = true → second = false → r < s) :
    (if first then 1 else 0) + (if second then 0 else 1) + r ≤ 1 + t := by
  cases first <;> cases second <;> simp at * <;> omega

/- The two differences in the numerator of the conditional
   coefficient, given k active pairs of which j are dirty. -/
theorem coefficient (n k m j : Int) :
    (k-j)*(n-k) - (n-k-(m-j))*k = m*k-n*j := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm j n, Int.mul_comm k n]
  omega

/- Summation by parts along one permutation. Flag 1 denotes a clean
   move. Integer arithmetic permits a reset at a dirty move. -/
def total (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => total f n + f n

theorem identity (r flag : Nat → Int) (n : Nat) :
    total (fun i => flag i * (r (i+1) - r i)) (n+1) =
      flag n * r (n+1) - flag 0 * r 0 +
      total (fun i => (flag i - flag (i+1)) * r (i+1)) n := by
  induction n with
  | zero => simp [total, Int.mul_sub]
  | succ n ih =>
    rw [total, ih]
    simp only [total, Int.mul_sub, Int.sub_mul]
    omega

/- Centring a rank in its range. This pointwise bound applies even
   when the rank itself includes the queried pattern. -/
theorem centred (q r z : Int) (lo : 0 ≤ r) (hi : r ≤ q) :
    (2*r-q)*z ≤ q * (if z < 0 then -z else z) := by
  split
  · next neg =>
    rw [Int.mul_neg]
    have h := Int.mul_le_mul_of_nonpos_right (show -q ≤ 2*r-q by omega)
      (show z ≤ 0 by omega)
    rw [Int.neg_mul] at h
    exact h
  · exact Int.mul_le_mul_of_nonneg_right (by omega) (by omega)

/- Decoding a total count using a sample of complementary indicators.
   m is half the available range, and y the estimate of the missing
   count on n sites with t active. -/
theorem recover (n t m y : Nat) (fit : t ≤ n)
    (a : y ≤ n-t+m-1) (b : n-t ≤ y + m) (pos : 0 < m) :
    ∃ j, j < 2*m ∧ y+t+m = n+j ∧ n+j-m-y = t := by
  exact ⟨y+t+m-n, by omega, by omega, by omega⟩

#print axioms charge
#print axioms coefficient
#print axioms identity
#print axioms centred
#print axioms recover
end HostOrder
