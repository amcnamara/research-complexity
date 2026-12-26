import Mathlib.Data.Fintype.Basic

/-! Six physical sites, indexed 0 through 5. Sets are little-endian masks.
Output bits are ordered by the old pairs 01, 02, 03, 12, 13, 23. -/
namespace NativeSwitch

def seen (z e : Nat) : Bool := z &&& e == e

def readout (z a b c d e f : Nat) : Nat :=
  (if seen z a then 1 else 0) + (if seen z b then 2 else 0) +
  (if seen z c then 4 else 0) + (if seen z d then 8 else 0) +
  (if seen z e then 16 else 0) + (if seen z f then 32 else 0)

def old (t : Nat) := readout t 3 5 9 6 10 12

def dataLinks (z : Nat) :=
  readout z 33 18 10 20 34 5 ||| readout z 48 40 3 9 24 17

def sites : Nat → Nat
  | 3 => 33
  | 5 => 18
  | 9 => 10
  | 6 => 20
  | 10 => 34
  | 12 => 5
  | 7 => 41
  | 11 => 35
  | 13 => 19
  | 14 => 25
  | 15 => 63
  | _ => 0

theorem allPatterns : ∀ t : Fin 16, sites t < 64 ∧ dataLinks (sites t) = old t := by
  decide +kernel

/-- Even a different realization of either indicated triple would be
forced to use the same copy of 02 as the listed pattern. -/
theorem forcedOpposite : ∀ z : Fin 64,
    (dataLinks z = old 7 → seen z 40 = true ∧ seen z 18 = false) ∧
    (dataLinks z = old 13 → seen z 18 = true ∧ seen z 40 = false) := by
  decide +kernel

/-- Force the endpoints of the three selected interior labels. Test
whether their union induces just those labels among the six chosen links. -/
def triplesClosed (choice : Nat) : Bool :=
  let a := if seen choice 1 then 48 else 33
  let b := if seen choice 2 then 40 else 18
  let c := if seen choice 4 then 3 else 10
  let d := if seen choice 8 then 9 else 20
  let e := if seen choice 16 then 24 else 34
  let f := if seen choice 32 then 17 else 5
  readout (a ||| b ||| d) a b c d e f == old 7 &&
  readout (a ||| c ||| e) a b c d e f == old 11 &&
  readout (b ||| c ||| f) a b c d e f == old 13 &&
  readout (d ||| e ||| f) a b c d e f == old 14

theorem noFixedSelection : ∀ c : Fin 64, triplesClosed c = false := by
  decide +kernel

#print axioms allPatterns
#print axioms forcedOpposite
#print axioms noFixedSelection
end NativeSwitch
