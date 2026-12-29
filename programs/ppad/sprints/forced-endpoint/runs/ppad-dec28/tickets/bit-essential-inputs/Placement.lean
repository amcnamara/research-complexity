import Std

namespace EssentialPlacement

-- M = m*w. d counts distinct surviving digits, H all positions in large
-- fields, p private digits, q those private digits in kept fields.
theorem retained {M d H p q : Nat}
    (digits : 399999*M ≤ 100000*d)
    (capacity : 100000*H ≤ 405001*M)
    (twice : 2*d ≤ H+p)
    (weakFields : 99*(p-q)+p ≤ H) :
    39489*M ≤ 10000*q := by omega

-- A whole record is unavailable if either slot has < .02w private bits.
-- On remaining records remove only the port with > .4w lost digits.
def off (w u v : Nat) : Nat := if 50*u < w ∨ 50*v < w then 1 else 0
def deny (k w u : Nat) : Nat := if 5*(k-u) > 2*w then 1 else 0
def ports (k w u v : Nat) : Nat :=
  if off w u v = 1 then 0 else deny k w u + deny k w v

theorem per_record {k w u v : Nat}
    (wide : 999*w ≤ 1000*k) (one : u ≤ k) (two : v ≤ k) :
    979*(off w u v*w) + 400*(ports k w u v*w) ≤ 1000*((k-u)+(k-v)) := by
  by_cases a : 50*u < w ∨ 50*v < w
  · simp [ports,off,a]
    omega
  by_cases b : 5*(k-u) > 2*w <;> by_cases c : 5*(k-v) > 2*w <;>
    simp [ports,off,deny,a,b,c,Nat.add_mul] <;> omega

-- E counts unavailable records, B denied ports on available ones.
-- Each unavailable record pays for two ports and at most one extra
-- return in the final incidence count.
theorem combined {m w E B q : Nat} (hw : 0 < w)
    (many : 39489*(m*w) ≤ 10000*q)
    (loss : 979*(E*w)+400*(B*w)+1000*q ≤ 4000*(m*w)) :
    1000*(3*E+B) ≤ 157*m := by
  apply Nat.le_of_mul_le_mul_right _ hw
  simp only [Nat.mul_assoc, Nat.add_mul]
  omega

-- Q kept fields, V of them in rows of R. err covers both the rare
-- words and the extra reads of the one temporary pair.
theorem visible {m n w q Q R V err : Nat} (hw : 0 < w)
    (width : 1000*n ≤ 2525*m)
    (many : 39489*(m*w) ≤ 10000*q)
    (fit : q ≤ Q*w)
    (small : 10000*err ≤ m)
    (readSet : Q+R ≤ 2*n+err)
    (second : m+V ≤ 2*R+err) :
    10000*V ≤ 12025*m := by
  have enough : 39489*m ≤ 10000*Q := by
    apply Nat.le_of_mul_le_mul_right _ hw
    rw [Nat.mul_assoc, Nat.mul_assoc]
    exact Nat.le_trans many (Nat.mul_le_mul_left _ fit)
  omega

theorem offsets {m w V q Z : Nat} (hw : 0 < w)
    (core : 10000*V ≤ 12025*m)
    (many : 39489*(m*w) ≤ 10000*q)
    (loss : 996*(Z*w) + 1000*q ≤ 1000*(V*w)+4000*(m*w)) :
    1000*Z ≤ 1259*m := by
  apply Nat.le_of_mul_le_mul_right _ hw
  have bound := Nat.mul_le_mul_right w core
  simp only [Nat.mul_assoc] at bound ⊢
  omega

-- Units scale rational counts to integers. M = m*D up to that scale.
-- Pairs lost on eligibility and port visibility are charged once,
-- those lost on switches are charged by two incidences.
theorem survives {M E B V Z pairs unusable blocked : Nat}
    (degrees : 1995*M ≤ 1000*pairs)
    (bad : 1000*(3*E+B) ≤ 157*M)
    (high : 10000*V ≤ 12025*M)
    (few : 1000*Z ≤ 1259*M)
    (first : 1000*unusable ≤ 1001*(2*E+B+V))
    (second : 2000*blocked ≤ 1001*(Z+2*E)) :
    4*M + 1000*(unusable+blocked) ≤ 1000*pairs := by omega

theorem remaining {w free hidden frozen : Nat} (large : 3000 ≤ w)
    (helper : w ≤ 50*free)
    (switch : 3*w ≤ 1000*hidden)
    (loss : 100000*frozen ≤ 202*w) :
    17*w + 1000*frozen ≤ 1000*free ∧ 2+frozen ≤ hidden := by omega

#print axioms retained
#print axioms per_record
#print axioms combined
#print axioms visible
#print axioms offsets
#print axioms survives
#print axioms remaining
end EssentialPlacement
