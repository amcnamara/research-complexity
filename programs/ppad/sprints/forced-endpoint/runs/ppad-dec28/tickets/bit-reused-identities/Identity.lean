import Std

namespace Reused
variable {L : Nat}

inductive Atom (L : Nat) where
  | fixed (b : Bool)
  | raw (j : Fin L) (neg : Bool)

inductive Wire (L : Nat) where
  | direct (a : Atom L)
  | tap (j : Nat) (neg : Bool)

structure Cell (L : Nat) where
  left : Wire L
  right : Wire L
  takeRight : Bool

def value (x : Fin L → Bool) : Atom L → Bool
  | .fixed b => b
  | .raw j neg => x j ^^ neg

def sign (n : Bool) : Atom L → Atom L
  | .fixed b => .fixed (b ^^ n)
  | .raw j m => .raw j (m ^^ n)

def route (names : List (Atom L)) : Wire L → Atom L
  | .direct a => a
  | .tap j n => sign n (names[j]?.getD (.fixed false))

def read (x : Fin L → Bool) (v : List Bool) : Wire L → Bool
  | .direct a => value x a
  | .tap j n => v[j]?.getD false ^^ n

theorem tapCorrect (x : Fin L → Bool) (a : List (Atom L)) (p : Wire L) :
    value x (route a p) = read x (a.map (value x)) p := by
  cases p with
  | direct => rfl
  | tap j n =>
    simp only [route, read, List.getElem?_map]
    cases h : a[j]? with
    | none => rfl
    | some b =>
      cases b with
      | fixed => rfl
      | raw q m => simp [sign, value, Bool.xor_assoc]

def selected (c : Cell L) := if c.takeRight then c.right else c.left

/- Taps use index zero for the last cell. On valid layouts
   every tap is in range. Both maps agree on a default as well. -/
def collapse : List (Cell L) → List (Atom L) → List (Atom L)
  | [], a => a
  | c :: cs, a => collapse cs (route a (selected c) :: a)

def compute (x : Fin L → Bool) : List (Cell L) → List Bool → List Bool
  | [], v => v
  | c :: cs, v => compute x cs (read x v (selected c) :: v)

theorem shared (x : Fin L → Bool) (cs : List (Cell L)) (a : List (Atom L)) :
    (collapse cs a).map (value x) = compute x cs (a.map (value x)) := by
  induction cs generalizing a with
  | nil => rfl
  | cons c cs ih => simp only [collapse, compute, ih, List.map_cons, tapCorrect]

theorem flatten (x : Fin L → Bool) (cs : List (Cell L)) (slots : List (Wire L)) :
    let flat := slots.map (route (collapse cs []))
    flat.length = slots.length ∧
      flat.map (value x) = slots.map (read x (compute x cs [])) := by
  dsimp
  constructor
  · exact List.length_map _
  rw [List.map_map]
  apply List.map_congr_left
  intro p _
  simp only [Function.comp_apply, tapCorrect, shared, List.map_nil]

/-- One cell for each raw index. The other pin receives zero.
    Name these cells here by their original indices. -/
def bank (j : Fin L) : Cell L :=
  ⟨.direct (.raw j false), .direct (.fixed false), false⟩

def useBank (x : Fin L → Bool) : Atom L → Bool
  | .fixed b => b
  | .raw j neg => read x [] (selected (bank j)) ^^ neg

theorem realize (x : Fin L → Bool) (flat : List (Atom L)) :
    flat.map (useBank x) = flat.map (value x) := by
  apply List.map_congr_left
  intro a _
  cases a <;> simp [useBank, bank, selected, read, value]

/-- Each charged identity can save at most its tap count less one
    when charged against the direct-pin limit. -/
theorem contacts (U saved repeated direct gatesRaw cap : Nat)
    (inline : U = repeated + direct)
    (saving : repeated ≤ gatesRaw + saved)
    (charge : direct + gatesRaw ≤ cap) :
    U ≤ cap + saved := by omega

theorem dense (L N rich err miss : Nat)
    (mass : 7*L+rich ≤ 2*N+err) (threshold : 3*L ≤ 11*rich+miss) :
    80*L ≤ 22*N+11*err+miss := by omega

#print axioms tapCorrect
#print axioms shared
#print axioms flatten
#print axioms realize
#print axioms contacts
#print axioms dense
end Reused
