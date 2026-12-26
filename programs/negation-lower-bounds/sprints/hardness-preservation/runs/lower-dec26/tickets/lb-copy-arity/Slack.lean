import Std

/- The active counts are taken over a common finite sample space.
   Each position is listed separately, with no independence assumptions. -/
namespace AritySlack

private theorem twice (p q : Nat) : p*q + p*q ≤ p*p + q*q := by
  have ord (i j : Nat) (h : i ≤ j) : i*j + i*j ≤ i*i + j*j := by
    have inc := Nat.mul_le_mul_right (j-i) h
    rw [Nat.mul_sub, Nat.mul_sub] at inc
    have hi := Nat.mul_le_mul_left i h
    have hj := Nat.mul_le_mul_left j h
    rw [Nat.mul_comm j i] at inc hj
    omega
  rcases Nat.le_total p q with h|h
  · exact ord p q h
  · rw [Nat.mul_comm p q, Nat.add_comm (p*p)]
    exact ord q p h

private theorem lower (n p q : Nat) (h : p+q ≤ n) :
    n * (p+q) ≤ 2 * (p*(n-q) + q*(n-p)) := by
  have aux := Nat.mul_le_mul_left (p+q) h
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm q p] at aux
  have a := twice p q
  rw [Nat.mul_sub, Nat.mul_sub, Nat.mul_add n, Nat.mul_comm n p,
      Nat.mul_comm n q, Nat.mul_comm q p]
  omega

/-- From the decorrelation estimate to the expected distance from the
    more frequent bit. p and q are the two counts of ones. -/
theorem mixed (n p q xorCount : Nat) (hn : 0 < n) (hp : p ≤ n) (hq : q ≤ n)
    (mix : p*(n-q) + q*(n-p) ≤ 4*(n*xorCount)) :
    min (p+q) ((n-p)+(n-q)) ≤ 8*xorCount := by
  have low : n * min (p+q) ((n-p)+(n-q)) ≤ 2*(p*(n-q) + q*(n-p)) := by
    by_cases h : p+q ≤ n
    · exact Nat.le_trans (Nat.mul_le_mul_left n (Nat.min_le_left _ _)) (lower n p q h)
    · have l := lower n (n-p) (n-q) (by omega)
      rw [show n-(n-p)=p by omega, show n-(n-q)=q by omega,
          Nat.mul_comm (n-p) q, Nat.mul_comm (n-q) p, Nat.add_comm (q*(n-p))] at l
      exact Nat.le_trans (Nat.mul_le_mul_left n (Nat.min_le_right _ _)) l
  apply Nat.le_of_mul_le_mul_left _ hn
  rw [Nat.mul_left_comm n 8]
  omega

structure Position (n : Nat) where
  p : Nat
  q : Nat
  up : Nat
  down : Nat
  hp : p ≤ n
  hq : q ≤ n
  balance : q + down = p + up
  mix : p*(n-q) + q*(n-p) ≤ 4*(n*(up+down))
  probeA : 100*down ≤ p
  probeB : 100*down ≤ n-q

variable {n : Nat}

def loss (i : Position n) := min (i.p+i.q) ((n-i.p)+(n-i.q))

theorem position (hn : 0 < n) (i : Position n) : loss i + 10*i.p ≤ 10*i.q := by
  have m := mixed n i.p i.q (i.up+i.down) hn i.hp i.hq i.mix
  have := i.balance
  have a := i.probeA
  have b := i.probeB
  unfold loss
  omega

def total (f : Position n → Nat) : List (Position n) → Nat
  | [] => 0
  | i :: rest => f i + total f rest

/-- The two mean weight bounds suffice even if positions are repeated. -/
theorem ball (hn : 0 < n) (xs : List (Position n)) (a d : Nat)
    (yes : n*a ≤ total Position.p xs) (no : total Position.q xs ≤ n*(a+d)) :
    total loss xs ≤ 10*(n*d) := by
  have all (ys : List (Position n)) :
      total loss ys + 10 * total Position.p ys ≤ 10 * total Position.q ys := by
    induction ys with
    | nil => simp [total]
    | cons i rest ih =>
      have := position hn i
      simp only [total]
      omega
  have := all xs
  rw [Nat.mul_add] at no
  omega

#print axioms mixed
#print axioms position
#print axioms ball
end AritySlack
