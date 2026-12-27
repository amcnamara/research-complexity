import Std

/- The parity-class control at a distinguished support, with arbitrary
   background away from its marker. No restriction on the number of stages.
   The cost hypothesis is closure under a single relabeling of the inputs. -/
namespace SwapControl

structure Word (R : Type) where
  a : Bool
  b : Bool
  c : Bool
  d : Bool
  e : Bool
  rest : R

variable {R : Type}

def change (x : Word R) : Word R :=
  ⟨x.a, x.c, x.b, x.e, x.d, x.rest⟩

def other (x : Word R) : Word R :=
  ⟨x.b, x.a, x.c, x.d, x.e, x.rest⟩

def rows (a b c d e : Bool) : Bool :=
  ((a != b) && c && d && !e) || (a && b && !c && e && !d)

def table (cut background : R → Bool) (x : Word R) : Bool :=
  if cut x.rest then rows x.a x.b x.c x.d x.e else background x.rest

theorem symmetric (cut background : R → Bool) (x : Word R) :
    table cut background (other x) = table cut background x := by
  rcases x with ⟨a,b,c,d,e,r⟩
  cases a <;> cases b <;> rfl

theorem support (cut background : R → Bool) (x : Word R) :
    (table cut background x != table cut background (change x)) =
      (cut x.rest && !x.a && x.b && x.c && (x.d != x.e)) := by
  rcases x with ⟨a,b,c,d,e,r⟩
  simp only [table, change]
  cases cut r
  · simp
  · cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> rfl

def first (r : R) (d : Bool) : Word R := ⟨false,true,true,d,!d,r⟩

theorem twoChanges [DecidableEq R] (r : R) (bg : R → Bool) (x : Word R) :
    table (fun z => decide (z = r)) bg x ≠
      table (fun z => decide (z = r)) bg (change x) ↔
    x = first r true ∨ x = first r false := by
  rw [← bne_iff_ne, support]
  rcases x with ⟨a,b,c,d,e,z⟩
  by_cases h : z = r
  · subst z
    cases a <;> cases b <;> cases c <;> cases d <;> cases e <;>
      simp [first]
  · simp [h, first]

theorem samePrice (C : (Word R → Bool) → Nat)
    (rename : ∀ f, C (f ∘ change) ≤ C f) (f : Word R → Bool) :
    C (f ∘ change) = C f := by
  exact Nat.le_antisymm (rename f) (rename (f ∘ change))

theorem unilateral [DecidableEq R] (C : (Word R → Bool) → Nat)
    (rename : ∀ f, C (f ∘ change) ≤ C f)
    (r : R) (bg : R → Bool) (s : Nat)
    (exactCost : C (table (fun z => decide (z = r)) bg) = s) :
    ∃ g, C g = s ∧ ∀ x, table (fun z => decide (z = r)) bg x ≠ g x ↔
      x = first r true ∨ x = first r false :=
  ⟨_ ∘ change, (samePrice C rename _).trans exactCost, twoChanges r bg⟩

#print axioms symmetric
#print axioms unilateral
end SwapControl
