import Std

namespace TwoPorts

/-- Inactive options on each pivot, left and right hub options, joint option.
The two hub edges compete. An occupied port has exactly one incident edge. -/
abbrev Choices :=
  Option Bool × Option Bool × Option Bool × Option Bool × Option (Bool × Bool)

def legal (e : Choices) : Bool :=
  let (l, r, a, b, j) := e
  (l.isSome.toNat + a.isSome.toNat + j.isSome.toNat == 1) &&
  (r.isSome.toNat + b.isSome.toNat + j.isSome.toNat == 1) &&
  !(a.isSome && b.isSome)

/-- Flags say whether each row takes its designated exit. -/
def pack (s t x w : Bool) : Choices :=
  match s, t with
  | false, false => (some x, some w, none, none, none)
  | true, false => (none, some w, some x, none, none)
  | false, true => (some w, none, none, some x, none)
  | true, true => (none, none, none, none, some (x,w))

def read (e : Choices) : Bool × Bool × Bool × Bool :=
  let (l, r, a, b, j) := e
  let (x, w) := j.getD (a.getD (b.getD (l.getD false)), r.getD (l.getD false))
  (l.isNone, r.isNone, x, w)

theorem recover : ∀ s t x w : Bool,
    legal (pack s t x w) ∧ read (pack s t x w) = (s,t,x,w) := by
  decide

theorem exhaust (l r a b : Option Bool) (j : Option (Bool × Bool)) :
    let e : Choices := (l, r, a, b, j)
    let (s,t,x,w) := read e
    legal e → pack s t x w = e := by
  cases l <;> cases r <;> cases a <;> cases b <;> cases j <;>
    simp [legal, read, pack]

/-- Coefficients of x, y_left, y_right, z_left and z_right, with x receiving
the independent cube term as well. Computed directly from edge labels. -/
def labels (e : Choices) : Nat × Nat × Nat × Nat × Nat :=
  let (l, r, a, b, j) := e
  let wt := fun u : Option Bool => (u.getD false).toNat
  let (x,w) := j.getD (false,false)
  (wt l + wt r + wt a + wt b + x.toNat + w.toNat,
   a.isSome.toNat + j.isSome.toNat, b.isSome.toNat + j.isSome.toNat,
   wt a + x.toNat, wt b + x.toNat)

theorem coefficients : ∀ s t x w : Bool,
    labels (pack s t x w) =
      (x.toNat + w.toNat, s.toNat, t.toNat, (s && x).toNat, (t && x).toNat) := by
  decide

#print axioms recover
#print axioms exhaust
#print axioms coefficients

end TwoPorts
