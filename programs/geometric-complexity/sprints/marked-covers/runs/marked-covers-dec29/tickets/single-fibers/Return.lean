import Std

/- Evaluate the actual 21 crossings on double transpositions.
   Each P is a row of five images. Products apply the right factor first.
   The four input pairs and the equivariance argument are in block.md. -/
namespace SingleFibers

structure P where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
  e : Nat
  deriving DecidableEq, Repr

def P.atSheet (p : P) : Nat → Nat
  | 1 => p.a
  | 2 => p.b
  | 3 => p.c
  | 4 => p.d
  | _ => p.e

def prod (p q : P) : P :=
  ⟨p.atSheet q.a, p.atSheet q.b, p.atSheet q.c, p.atSheet q.d, p.atSheet q.e⟩

def unit : P := ⟨1,2,3,4,5⟩

def doubles : List P := [
  ⟨1,3,2,5,4⟩, ⟨1,4,5,2,3⟩, ⟨1,5,4,3,2⟩, ⟨2,1,3,5,4⟩, ⟨2,1,4,3,5⟩,
  ⟨2,1,5,4,3⟩, ⟨3,2,1,5,4⟩, ⟨3,4,1,2,5⟩, ⟨3,5,1,4,2⟩, ⟨4,2,5,1,3⟩,
  ⟨4,3,2,1,5⟩, ⟨4,5,3,1,2⟩, ⟨5,2,4,3,1⟩, ⟨5,3,2,4,1⟩, ⟨5,4,3,2,1⟩]

structure Strand where
  origin : Nat
  label : P
  transport : P

def Strand.under (s over : Strand) : Strand :=
  -- An over-label is its own inverse at both crossing signs.
  ⟨s.origin, prod (prod over.label s.label) over.label, prod s.transport over.label⟩

abbrev Triple := Strand × Strand × Strand

def left (t : Triple) : Triple :=
  let (p, q, r) := t
  (q, p.under q, r)

def backLeft (t : Triple) : Triple :=
  let (p, q, r) := t
  (q.under p, p, r)

def right (t : Triple) : Triple :=
  let (p, q, r) := t
  (p, r, q.under r)

def backRight (t : Triple) : Triple :=
  let (p, q, r) := t
  (p, r.under q, q)

def run (x y z : P) : Triple :=
  let t : Triple := (⟨1,x,unit⟩, ⟨2,y,unit⟩, ⟨3,z,unit⟩)
  let t := Nat.repeat backRight 4 t
  let t := Nat.repeat left 6 t
  let t := Nat.repeat right 5 t
  Nat.repeat backLeft 6 t

def X : P := ⟨2,1,4,3,5⟩
def Y : P := ⟨3,5,1,4,2⟩
def Z : P := ⟨5,3,2,4,1⟩

-- Each entry records the closing input, the two output labels,
-- the physical origins in output order and the two through multipliers.
structure Result where
  choice : P
  first : P
  second : P
  origins : Nat × Nat × Nat
  path1 : P
  path2 : P
  deriving DecidableEq, Repr

def row (y : P) : List Result :=
  doubles.filterMap fun z =>
    let (a, b, c) := run X y z
    if c.label = z then
      some ⟨z, a.label, b.label, (a.origin, b.origin, c.origin),
            a.transport, prod c.transport b.transport⟩
    else none

def entry (y z : P) : Result := ⟨z, X, y, (1, 3, 2), unit, y⟩

set_option maxHeartbeats 3000000

theorem equal : row X = [entry X X] := by decide +kernel

theorem commuting :
    let y : P := ⟨3,4,1,2,5⟩
    row y = [entry y y] := by decide +kernel

theorem orderThree :
    let y : P := ⟨2,1,5,4,3⟩
    row y = [entry y y] := by decide +kernel

theorem orderFive : row Y = [entry Y Y, entry Y Z] := by decide +kernel

theorem difference :
    prod Z Y = prod Y Z ∧ (prod Z Y) = ⟨2,1,5,4,3⟩ := by decide +kernel

#print axioms equal
#print axioms commuting
#print axioms orderThree
#print axioms orderFive
#print axioms difference

end SingleFibers
