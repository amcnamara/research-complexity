import Std

namespace Repeat

/- On a live true step, if the address is below m-k, test the low
   subset containing a witness and as many lost coordinates as fit.
   The bound "low" comes from testing the actual child on this subset. -/
theorem debit (m k p w q a : Nat) (fits : k ≤ p ∧ p ≤ w)
    (low : m + min (w-q) (p-k) ≤ p+a) (short : a < m-k) :
    m + (w-q) ≤ p+a := by
  omega

theorem step (m p w q a u g : Nat) (start : u+p=m)
    (paid : m + (w-q) ≤ p+a) :
    w+u+g ≤ q+(a+g) := by
  omega

theorem below (m r g q a : Nat) (gok : g ≤ r) (low : q+a ≤ m+(r-g)) :
    q+(a+g) ≤ m+r := by
  omega

theorem endSmall (m r k g w u : Nat) (keep : g ≤ r)
    (still : w+u ≤ m+r) (high : m-k+g ≤ u) :
    w ≤ k+(r-g) := by
  omega

/- A trace still inside the interval after d true transitions.
   The next unary address is at least base (= m-k+g) or the sum
   grows by g. Once above base the first alternative persists. -/
theorem endpoint (d m r g base : Nat) (sum u : Nat → Nat)
    (initial : m ≤ sum 0) (last : sum d ≤ m+r)
    (progress : ∀ i, i < d → base ≤ u (i+1) ∨ sum i + g ≤ sum (i+1))
    (sticky : ∀ i, 0 < i → i < d → base ≤ u i → base ≤ u (i+1))
    (enough : r < d*g) : base ≤ u d := by
  have alt : ∀ j, j ≤ d → (0 < j ∧ base ≤ u j) ∨ m + j*g ≤ sum j := by
    intro j bound
    induction j with
    | zero => right; simpa using initial
    | succ j ih =>
      rcases ih (by omega) with h | h
      · exact .inl ⟨by omega, sticky j h.1 bound h.2⟩
      rcases progress j bound with a | b
      · exact .inl ⟨by omega, a⟩
      · right; rw [Nat.succ_mul]; omega
  rcases alt d (by omega) with h | h
  · exact h.2
  omega

/- Multiple children can be tested on the same low word. If one fires
   with at most B deletions there, no more than B could be lost on the
   current word and its sum grows by at least g. -/
theorem paired (m p w q u a B g extra : Nat)
    (start : u+p=m) (placed : min (w-q) (B+1) ≤ extra)
    (budget : extra ≤ B) (hit : m + extra ≤ p+a) :
    w ≤ q+B ∧ w+u+g ≤ q+(a+g) := by
  omega

theorem room (m p w u k r B slots rem : Nat) (start : u+p=m)
    (inside : w+u ≤ m+r) (deep : k+r+rem*B+slots*(B+1) ≤ w) :
    k+slots*(B+1) ≤ p := by
  omega

theorem descend (k r B slots rem w q : Nat)
    (deep : k+r+(rem+1)*B+slots*(B+1) ≤ w) (loss : w ≤ q+B) :
    k+r+rem*B+slots*(B+1) ≤ q := by
  rw [Nat.succ_mul] at deep
  omega

#print axioms debit
#print axioms step
#print axioms below
#print axioms endSmall
#print axioms endpoint
#print axioms paired
#print axioms room
#print axioms descend
end Repeat
