/- Seven equally spaced tests for the cubic response proof.
   Clear denominators and rescale t = n/6 before using these integer identities. -/
import Std

namespace PathCurve

def poly (a b c d e f g n : Int) :=
  a + b*n + c*(n*n) + d*(n*n*n) + e*(n*n*n*n) + f*(n*n*n*n*n) + g*(n*n*n*n*n*n)

def first (p : Int → Int) :=
  -1764*p 0 + 4320*p 1 - 5400*p 2 + 4800*p 3 - 2700*p 4 + 864*p 5 - 120*p 6

def fourth (p : Int → Int) :=
  175*p 0 - 930*p 1 + 2055*p 2 - 2420*p 3 + 1605*p 4 - 570*p 5 + 85*p 6

def sixth (p : Int → Int) :=
  p 0 - 6*p 1 + 15*p 2 - 20*p 3 + 15*p 4 - 6*p 5 + p 6

theorem extract (a b c d e f g : Int) :
    let p := poly a b c d e f g
    first p = 720*b ∧ fourth p = 720*e ∧ sixth p = 720*g := by
  simp [first, fourth, sixth, poly]
  omega

/-- Coefficients for the product P*(unit - P), in integer units. -/
def loss (unit a b c : Int) :=
  poly 0 (a*unit) (b*unit-a*a) (c*unit-(a*b+b*a))
    (-(a*c+b*b+c*a)) (-(b*c+c*b)) (-(c*c))

def curve (a b c n : Int) := a*n+b*(n*n)+c*(n*n*n)

theorem expand (unit a b c n : Int) :
    loss unit a b c n = curve a b c n * (unit - curve a b c n) := by
  simp only [loss, poly, curve, Int.zero_add, Int.mul_add, Int.add_mul, Int.mul_sub,
    Int.sub_mul, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.mul_assoc,
    Int.mul_left_comm, Int.mul_comm]
  omega

theorem high (unit a b c : Int) :
    fourth (loss unit a b c) = -(720*(b*b + (a*c+c*a))) ∧
    sixth (loss unit a b c) = -(720*(c*c)) := by
  have h := (extract 0 (a*unit) (b*unit-a*a) (c*unit-(a*b+b*a))
    (-(a*c+b*b+c*a)) (-(b*c+c*b)) (-(c*c))).2
  unfold loss
  omega

#print axioms extract
#print axioms expand
#print axioms high
end PathCurve
