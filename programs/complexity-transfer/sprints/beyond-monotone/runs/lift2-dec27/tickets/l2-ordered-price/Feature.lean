/-! A single AND of two listed bits. Counts in adverse are in thirtieths.
    In mass, l is the old calibration advantage times the old middle weight.
    All weight inequalities are homogeneous after clearing denominators. -/
namespace Feature

def score (x y z w t : Bool) : Nat :=
  3*(x && y).toNat + z.toNat + w.toNat + t.toNat

theorem localDecision (x y z w t : Bool) :
    (5 < 2 * score x y z w t) ↔
      ((x && y) || (z && w && t)) = true := by
  cases x <;> cases y <;> cases z <;> cases w <;> cases t <;> decide

theorem adverse (x y z w t : Nat) :
    12*(x+y) + 18*(z+w+t) + 2*(x+y+z+w+t)
    ≤ 15*(x+y) + 20*(z+w+t) := by omega

theorem mass (x y z w t l : Nat)
    (h : 15*(x+y) + 20*(z+w+t) <
      30*l + 12*(x+y) + 18*(z+w+t)) :
    x+y+z+w+t < 15*l := by omega

#print axioms localDecision
#print axioms adverse
#print axioms mass
end Feature
