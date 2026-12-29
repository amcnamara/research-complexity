import Std

namespace BalancedReach

-- U contains all rows retained after peeling. The exceptional seeds are
-- the B addresses of variable fields, plus at most b other rows.
theorem inside {B b u j h J n m : Nat}
    (charge : u ≤ B + j + 2*b)
    (rows : 2*u = h+j) (part : j ≤ J)
    (capacity : 4*m+J ≤ 2*n+b) :
    h+4*m ≤ 2*(n+B)+5*b := by omega

-- d counts the distinct old digits remaining after high multiplicities
-- and non-name positions have been removed. Each blocked digit has a
-- distinct occurrence in one of the h retained variable fields.
theorem exposed {d h w safe m n B b : Nat}
    (many : 4*m*w ≤ d+b*w)
    (cost : d ≤ safe+h*w)
    (bound : h+4*m ≤ 2*(n+B)+5*b)
    (gap : n+B+5*b ≤ 4*m) :
    4*b*w ≤ safe := by
  have a := Nat.mul_le_mul_right w bound
  have c := Nat.mul_le_mul_right w gap
  simp only [Nat.add_mul,Nat.mul_assoc] at a c many ⊢
  omega

-- Each of two switches has two exchanges. A setting can be idle
-- or can ask the same witness for a fixed bit.
def fail (r : Bool) : Option Bool → Bool
  | none => false
  | some false => r
  | some true => !r

theorem gate (r a b : Bool) :
    (!(fail r (some a) || fail r (some (!b))) = true) ↔
       (a ≠ b ∧ r = a) := by
  cases a <;> cases b <;> cases r <;> decide

theorem crossed (r a : Bool) :
    ((r && !a) ^^ (!r && a)) = fail r (some a) := by
  cases r <;> cases a <;> decide

-- A whole row of G has C printed bits. Either activation of a switch
-- in the row can introduce the owners of at most two arguments.
theorem quota {C o inputs switches extras listed : Nat}
    (a : o ≤ 1) (b : inputs ≤ 2) (c : switches ≤ C)
    (d : extras ≤ 4*switches)
    (e : listed ≤ o + inputs + switches + extras) :
    listed ≤ 3+5*C := by omega

#print axioms inside
#print axioms exposed
#print axioms gate
#print axioms crossed
#print axioms quota
end BalancedReach
