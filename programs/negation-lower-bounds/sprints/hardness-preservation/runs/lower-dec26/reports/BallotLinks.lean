import Std

/- Clear probabilities to integer counts. The directed gap on the product
   side is for one ground set, even when the witness is spread over copies. -/
namespace BallotLinks

theorem smallHit {a n c b : Nat}
    (small : 4*a ≤ n) (minimal : 4*a*(c-1) < n)
    (hit : n ≤ 2*(b*c)) : a ≤ b := by
  have cp : 0 < c := by
    apply Classical.byContradiction
    intro no
    have z : c = 0 := by omega
    rw [z, Nat.mul_zero] at hit
    omega
  have split : 4*a*(c-1) + 4*a = 4*a*c := by
    calc
      _ = 4*a*((c-1)+1) := by rw [Nat.mul_add, Nat.mul_one]
      _ = _ := by rw [Nat.sub_add_cancel cp]
  apply Classical.byContradiction
  intro bad
  have lt := Nat.mul_lt_mul_of_pos_right (show b < a by omega) cp
  rw [Nat.mul_assoc 4 a c] at split
  omega

/-- A fixed draw need not get every position right. The hypotheses concern
    the mean ranks after summing over the words at a position and the coins. -/
theorem charge (rank : Nat → Nat) (n gain debit : Nat)
    (forward : ∀ i < n, rank (2*i) + gain ≤ rank (2*i+1) + debit)
    (bridge : ∀ i < n, rank (2*i+1) ≤ rank (2*i+2) + debit) :
    rank 0 + n*gain ≤ rank (2*n) + 2*(n*debit) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (fun i hi => forward i (by omega)) (fun i hi => bridge i (by omega))
    have step := forward n (by omega)
    have link := bridge n (by omega)
    rw [Nat.succ_mul n gain, Nat.succ_mul n debit, Nat.mul_succ 2 n]
    omega

/-- A strictly subunit loss does not consume an integer drop. -/
theorem roundUp {n g b loss : Nat} (tight : loss < g)
    (le : n*g ≤ b*g + loss) : n ≤ b := by
  apply Classical.byContradiction
  intro bad
  have step := Nat.mul_le_mul_right g (show b+1 ≤ n by omega)
  rw [Nat.succ_mul] at step
  omega

#print axioms smallHit
#print axioms charge
#print axioms roundUp
end BallotLinks
