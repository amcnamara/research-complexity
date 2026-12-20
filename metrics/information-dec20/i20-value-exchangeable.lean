import Std

namespace ValueExchangeable

/-- Scale the posterior weights to integers with denominator D.
For a uniform k-subset of s positions, distinct inclusion indicators
have covariance ≤ 0. This is the cross-multiplied numerator after
cancelling one factor k/s. -/
theorem peerCov (k s : Nat) (le : k ≤ s) :
    (k - 1) * s ≤ k * (s - 1) := by
  rw [Nat.sub_mul, Nat.mul_sub, Nat.one_mul, Nat.mul_one]
  omega

/-- On shapes with maximum numerator at most H the sum of squares
is bounded by H times the total mass. -/
theorem squares (xs : List Nat) (H : Nat) (small : ∀ t ∈ xs, t ≤ H) :
    (xs.map fun t => t*t).sum ≤ H*xs.sum := by
  induction xs with
  | nil => simp
  | cons t ts ih =>
    have u := Nat.mul_le_mul_right t (small t (by simp))
    have v := ih (fun z hz => small z (by simp [hz]))
    simp only [List.sum_cons, List.map_cons, Nat.mul_add]
    exact Nat.add_le_add u v

/-- Remaining demand after the two posterior exclusions. -/
theorem demand (total large hit miss L : Nat)
    (mass : L ≤ 2*total) (split : total ≤ large + hit + miss)
    (markov : 16*large ≤ L) (cheb : 4*hit ≤ L) :
    3*L ≤ 16*miss := by omega

#print axioms peerCov
#print axioms squares
#print axioms demand
end ValueExchangeable
