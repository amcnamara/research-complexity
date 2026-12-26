import Std

namespace Tight

/-- A certifies yes. B is necessary for yes. above marks layers
    strictly above the bottom. top marks the last layer. -/
def programRank (A B above top : Bool) (cap r c : Nat) : Nat :=
  if A then (if above then cap else c)
  else if B then r
  else if top then c else 0

/-- All extra inputs enter positively. In particular notALow and
    notBHigh may be incorrect away from their respective endpoints. -/
def query (A B above top notALow notBHigh : Bool) (r f c t : Nat) : Prop :=
  (A = true ∧ (above = true ∨ t ≤ 2*c+1)) ∨
  (B = true ∧ t ≤ 2*r+f ∧ (above = true ∨ notALow = true)) ∨
  (top = true ∧ notBHigh = true ∧ t ≤ 2*c)

theorem capBound (A B above top : Bool) (cap r c : Nat)
    (hr : r ≤ cap) (hc : c ≤ cap) :
    programRank A B above top cap r c ≤ cap := by
  cases A <;> cases B <;> cases above <;> cases top <;>
    simp [programRank, hr, hc]

theorem programmedCut (A B above top notALow notBHigh : Bool)
    (cap r f c t : Nat)
    (yes : A = true → f = 1) (no : B = false → f = 0)
    (low : above = false → notALow = !A)
    (high : top = true → notBHigh = !B)
    (start : 0 < t) (stop : t ≤ 2*cap+1) :
    query A B above top notALow notBHigh r f c t ↔
    t ≤ 2 * programRank A B above top cap r c + f := by
  cases A <;> cases B <;> cases above <;> cases top <;>
    simp_all [programRank, query] <;> omega

theorem witnessPair (cap oldYes oldNo i : Nat) (other1 other2 : Bool) :
    programRank true true false other1 cap oldYes i = i ∧
    programRank false false other2 true cap oldNo i = i := by
  simp [programRank]

/-- The two proposed complements at each saved sorting comparator. -/
theorem invert (x y : Bool) :
    (!(x || y) || (y && !(x && y))) = !x ∧
    (!(x || y) || (x && !(x && y))) = !y := by
  cases x <;> cases y <;> decide

#print axioms capBound
#print axioms programmedCut
#print axioms witnessPair
#print axioms invert

end Tight
