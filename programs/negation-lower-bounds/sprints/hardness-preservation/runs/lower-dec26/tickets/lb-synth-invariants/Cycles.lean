import Std

/- Check the switch settings and layer substitution. The graph → switch
   implications are proved separately.  No assumption about unused levels. -/
namespace LayerControl

abbrev Flags := Bool × Bool × Bool × Bool

def cycle (f : Flags) : Bool :=
  (f.1 && f.2.1) || (f.2.2.1 && f.2.2.2)

def first : Flags := (true, true, false, false)
def second : Flags := (false, false, true, true)
def absent : Flags := (false, false, true, false)
def compensate : Flags := (false, true, true, true)

def ones (f : Flags) :=
  f.1.toNat + f.2.1.toNat + f.2.2.1.toNat + f.2.2.2.toNat

def edges (f : Flags) : (Bool × Bool × Bool) × (Bool × Bool × Bool) :=
  ((f.1, f.1, f.2.1), (f.2.2.1, f.2.2.2, true))

def seesAll (v : Bool × Bool × Bool) := v.1 && v.2.1 && v.2.2

theorem switchCorrect (f : Flags) :
    (seesAll (edges f).1 || seesAll (edges f).2) = cycle f := by
  rcases f with ⟨(_ | _), (_ | _), (_ | _), (_ | _)⟩ <;> decide

theorem sameWeight :
    (cycle first && cycle first) = true ∧
    (cycle absent && cycle compensate) = false ∧
    ones first + ones first = ones absent + ones compensate ∧
    (edges compensate) = (edges first).swap ∧
    ones first = ones second ∧ cycle second = true := by decide

def replace (x w lo b i j d : Nat) : Nat :=
  if x < w then i else if x = w then lo + d else lo + b + j

theorem lowerCut (x w lo b i j d t : Nat) (ht : t < lo) :
    t ≤ replace x w lo b i j d ↔ w ≤ x ∨ t ≤ i := by
  unfold replace
  split <;> (try split) <;> omega

theorem layerCut (x w lo b i j d t : Nat) (hi : i < lo) (ht : t < b) :
    lo + t ≤ replace x w lo b i j d ↔ w < x ∨ (w ≤ x ∧ t ≤ d) := by
  unfold replace
  split <;> (try split) <;> omega

theorem upperCut (x w lo b i j d t : Nat) (hi : i < lo) (hd : d < b) :
    lo + b + t ≤ replace x w lo b i j d ↔ w < x ∧ t ≤ j := by
  unfold replace
  split <;> (try split) <;> omega

#print axioms switchCorrect
#print axioms sameWeight
#print axioms lowerCut
#print axioms layerCut
#print axioms upperCut
end LayerControl
