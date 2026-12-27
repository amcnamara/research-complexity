import Std

namespace Pair

/-- The left party owns both required zeros in the two selected ports.
    The right party's all-ones test is a singleton in each. -/
structure Side where
  t : Bool
  a : Bool
  b : Bool
  c : Bool
  d : Bool

def revP (x y : Side) : Prop :=
  ¬ (x.t = false ∧ x.a = false ∧ x.b = true) ∧ ¬ (y.b = true)

def revQ (x y : Side) : Prop :=
  ¬ (x.a = false ∧ x.b = false ∧ x.c = true) ∧ ¬ (y.c = true)

def revR (x y : Side) : Prop :=
  ¬ (x.b = false ∧ x.c = false ∧ x.d = true) ∧ ¬ (y.d = true)

def domain (x y : Side) := revP x y ∧ revQ x y

def failR (x y : Side) :=
  (x.b && y.b) = false ∧ (x.c && y.c) = false ∧ (x.d && y.d) = true

def failS (x y : Side) :=
  (x.b && y.b) = false ∧ (x.c && y.c) = false ∧ (x.d && y.d) = false

theorem witness : ∃ x y, domain x y ∧ revR x y := by
  let w : Side := ⟨false,false,false,false,false⟩
  exact ⟨w,w,by simp [domain,revP,revQ,revR,w]⟩

theorem both (x y : Side) (h : domain x y) :
    (x.b && y.b) = false ∧ (x.c && y.c) = false := by
  simp [Bool.eq_false_iff.mpr h.1.2,Bool.eq_false_iff.mpr h.2.2]

/-- Full promised rectangle and the three disjoint terminal rectangles.
    Only x.d is read before the second query. -/
theorem covered (x y : Side) :
    x.d = false ∨ (x.d = true ∧ (y.d = false ∨ y.d = true)) := by
  cases x.d <;> cases y.d <;> simp

theorem early (x y : Side) (h : domain x y) (a : x.d = false) :
    failS x y := ⟨(both x y h).1,(both x y h).2,by simp [a]⟩

theorem late (x y : Side) (h : domain x y) (b : y.d = false) :
    failS x y := ⟨(both x y h).1,(both x y h).2,by simp [b]⟩

theorem last (x y : Side) (h : domain x y) (a : x.d = true) (b : y.d = true) :
    failR x y := ⟨(both x y h).1,(both x y h).2,by simp [a,b]⟩

theorem three (x y : Side) (h : domain x y) (r : revR x y) :
    failS x y := late x y h (Bool.eq_false_iff.mpr r.2)

/-- In a mixed promise, one party has u=1 from a singleton zero.
    If that party did not test v, reversing the link forces t=0. -/
theorem switchOff (u t t' : Bool) (hu : u = true)
    (miss : ¬ (u = true ∧ t = true)) : (t && t') = false := by
  have ht : t = false := Bool.eq_false_iff.mpr fun h => miss ⟨hu,h⟩
  simp [ht]

#print axioms witness
#print axioms both
#print axioms covered
#print axioms early
#print axioms late
#print axioms last
#print axioms three
#print axioms switchOff
end Pair
