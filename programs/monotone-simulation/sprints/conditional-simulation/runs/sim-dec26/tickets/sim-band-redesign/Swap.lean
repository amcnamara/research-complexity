import Std

namespace RankSwap

/- The start and end each have label zero. At every intermediate
   address before the last one there is also a yes before the next no.
   A rank can rise by at most one per address and must rise at a fall. -/
theorem forced (r : Nat → Nat) (a : Nat)
    (flat : ∀ i, i < a → r (i+1) ≤ r i + 1)
    (fall : ∀ i, i < a → r i < r (i+1)) : r a = r 0 + a := by
  induction a with
  | zero => simp
  | succ a ih =>
    have h := ih (fun i e => flat i (by omega)) (fun i e => fall i (by omega))
    have l := fall a (by omega)
    have u := flat a (by omega)
    omega

/- Offset in units of 1/8, after clearing a common denominator. -/
theorem mark (a x y l r c : Int) (rise : r = l + a) (ha : 0 ≤ a)
    (left : 8*x ≤ 8*l+c+a) (right : 8*r+c ≤ 8*y+a) :
    4*x+3*a ≤ 4*y ∧ 2*x+a ≤ 2*y := by omega

/- At a marked trial a union pays half a block, even if the actual
   replacement move had no coordinatewise comparison. -/
theorem unionPayment (x y u a : Nat) (mx : x ≤ u) (my : y ≤ u) :
    (if 2*x+a ≤ 2*y then a else 0) ≤ 2*(u-x) := by
  split <;> omega

/- The gap in the sum is two. The right boundary has two terms. -/
def gains (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => gains f n + (f (n+2) - f n)

theorem boundary (f : Nat → Nat) (up : ∀ i, f i ≤ f (i+1)) (n : Nat) :
    f 0 + f 1 + gains f n = f n + f (n+1) := by
  induction n with
  | zero => simp [gains]
  | succ n ih =>
    have x := up n
    have y : f (n+1) ≤ f (n+2) := up (n+1)
    change f 0 + f 1 + gains f (n+1) = f (n+1) + f (n+2)
    simp only [gains]
    omega

theorem price (f : Nat → Nat) (up : ∀ i, f i ≤ f (i+1)) (n d : Nat)
    (bound : ∀ i, f i ≤ f 0+d) : gains f n ≤ 2*d := by
  have p := boundary f up n
  have l : f 0 ≤ f 1 := up 0
  have u := bound n
  have v := bound (n+1)
  omega

/- In the disclosed bin one marked slot turns on and none turn off. -/
theorem encode (a old new extra r r' k cap : Nat)
    (change : old+1 ≤ new) (rises : r' = r+a)
    (fits : new+extra ≤ k) (size : a*k ≤ cap) :
    a*(old+extra)+r' ≤ a*(new+extra)+r ∧ a*(new+extra) ≤ cap := by
  have h := Nat.mul_le_mul_left a (show old+extra+1 ≤ new+extra by omega)
  have p := Nat.mul_le_mul_left a fits
  rw [Nat.mul_succ] at h
  omega

#print axioms forced
#print axioms mark
#print axioms unionPayment
#print axioms boundary
#print axioms price
#print axioms encode
end RankSwap
