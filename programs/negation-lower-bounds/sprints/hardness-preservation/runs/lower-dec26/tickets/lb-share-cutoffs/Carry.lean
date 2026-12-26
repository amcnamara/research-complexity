import Std

/-!
The two-cell repair in weighted units. Clear a common denominator in
any application to rational targets. a is the graph weight of the first
receiving cell, h its tree weight. The second receives at (a-1,h+1).
-/
namespace PinCarry

def first (d e : Int) := (d + 1) * e
def second (d e : Int) := -(d * e)
def lump (h d e : Int) := (h + 1) * (d * e)

theorem number (d e : Int) : first d e + second d e = e := by
  simp only [first, second, Int.add_mul, Int.one_mul]
  omega

theorem moment (a d e : Int) :
    a * first d e + (a-1) * second d e = (a+d) * e := by
  simp only [first, second, Int.mul_neg, Int.sub_mul, Int.add_mul, Int.mul_add, Int.one_mul]
  omega

/-- The input incidence sum is (h-d)*e. Adding the lump to one coordinate
of its vector and carrying the opposite on its own gives the right sums. -/
theorem incidence (h d e y : Int) (given : y = (h-d)*e) :
    y + lump h d e = h * first d e ∧
    -(lump h d e) = (h+1) * second d e ∧
    (y + lump h d e) + -(lump h d e) = y := by
  subst y
  simp only [first, second, lump, Int.mul_neg, Int.sub_mul, Int.add_mul,
    Int.mul_add, Int.one_mul, Int.mul_assoc]
  exact ⟨by omega, trivial, by omega⟩

/-- If the original weighted moment is a multiple of Q and so is every
rounded s*binom(Q,s) term removed so far, the remainder is too. -/
theorem last (q total removed r : Int) (orig : q ∣ total)
    (done : q ∣ removed) (rem : removed + r = total) : q ∣ r := by
  obtain ⟨a, ha⟩ := orig
  obtain ⟨b, hb⟩ := done
  exact ⟨a-b, by rw [Int.mul_sub]; omega⟩

#print axioms number
#print axioms moment
#print axioms incidence
#print axioms last
end PinCarry
