import Mathlib.Data.Bool.Basic

namespace UnaryMinimal

-- These variables are truth values of clause literals.
def pad (x y z a b : Bool) : Bool :=
  (if a then x else if b then y else z)

theorem projectPad : ∀ x y z, pad x y z x y = (x || y || z) := by decide

theorem privatePad : ∀ a b, pad false false false a b = false := by decide

-- A child flip can cause exactly the chosen implication to fail.
-- Coordinates are parent, left child, right child, in directed order.
def errors (p l r : Bool) : Bool × Bool × Bool :=
  (p && !l, l && !r, r && !p)

theorem isolate :
    errors true false true = (true, false, false) ∧
    errors false true false = (false, true, false) ∧
    errors false false true = (false, false, true) := by decide

-- A choice of either share leaves the decoded value arbitrary.
theorem mask : ∀ value share : Bool,
    (share ^^ (value ^^ share)) = value ∧
    ((!share) ^^ (value ^^ share)) = !value ∧
    ((value ^^ share) ^^ share) = value ∧
    ((value ^^ share) ^^ (!share)) = !value := by decide

-- The local one-sided decoder has two clauses, indexed by the first share.
def bad (k value a b r : Bool) : Bool :=
  (a == k) && ((a ^^ b) == value) && (r != value)

theorem privateDecoder : ∀ k v : Bool,
    bad k v k (k ^^ v) (!v) = true ∧ bad (!k) v k (k ^^ v) (!v) = false := by decide

theorem decoder : ∀ v a b r : Bool,
    (bad false v a b r || bad true v a b r) =
      (((a ^^ b) == v) && (r != v)) := by decide

-- Six clauses in the bounded-occurrence enforcer at its off value.
def failures (a b c d : Bool) : Bool × Bool × Bool × Bool × Bool × Bool :=
  (!a && b, !a && !b && c, !b && !c && d, !b && !c && !d, a && d, a && !d)

theorem forced : ∀ a b c d,
    failures a b c d ≠ (false,false,false,false,false,false) := by decide

theorem privateOff :
    failures false true false false = (true,false,false,false,false,false) ∧
    failures false false true false = (false,true,false,false,false,false) ∧
    failures false false false true = (false,false,true,false,false,false) ∧
    failures false false false false = (false,false,false,true,false,false) ∧
    failures true false true true = (false,false,false,false,true,false) ∧
    failures true false true false = (false,false,false,false,false,true) := ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

#print axioms projectPad
#print axioms privatePad
#print axioms isolate
#print axioms mask
#print axioms privateDecoder
#print axioms decoder
#print axioms forced
#print axioms privateOff
end UnaryMinimal
