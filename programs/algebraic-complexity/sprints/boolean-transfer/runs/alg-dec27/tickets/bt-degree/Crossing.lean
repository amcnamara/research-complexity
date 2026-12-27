import Std

/- The four-label block in crossing.md. Coordinates are bits in F2.
   A rectangle across xu|yv is the AND of one predicate on each side.
   The first summand factors across xy|uv. -/
namespace FourLabels

abbrev L := Fin 4

def pair (a b x u : L) : Bool :=
  (x == a && u == b) || (x == b && u == a)

def rect (a b x y u v : L) : Bool :=
  pair a b x u && pair a b y v

def six (x y u v : L) : Bool :=
  rect 0 1 x y u v ^^ rect 0 2 x y u v ^^ rect 0 3 x y u v ^^
  rect 1 2 x y u v ^^ rect 1 3 x y u v ^^ rect 2 3 x y u v

theorem crossing : ∀ x y u v : L,
    (x == v && y == u) = (((x == y) && (u == v)) ^^ six x y u v) := by
  decide +kernel

-- The two costs are 4 and 4 sqrt(6). This checks 4 sqrt(6) < 16 - 4.
theorem saving : (4 : Nat) ^ 2 * 6 < (16 - 4) ^ 2 := by decide

#print axioms crossing
#print axioms saving
end FourLabels
