import Mathlib.Data.Bool.Basic
import Mathlib.Data.Int.Basic

/-! A root edge and one optional two-port block per name.
The right predicate can use increasing tuples as its active names. -/
namespace FreePairs

abbrev Vertex (Z : Type) := Option Z × Bool

variable {Z W : Type}

def active (u : Z → Bool) : Option Z → Bool
  | none => true
  | some z => u z

def succ (u : Z → Bool) (x : Vertex Z) : Vertex Z :=
  (x.1, if active u x.1 then true else !x.2)

def pred (u : Z → Bool) (x : Vertex Z) : Vertex Z :=
  (x.1, if active u x.1 then false else !x.2)

def answer (u : Z → Bool) (x : Vertex Z) : Prop :=
  x ≠ (none, false) ∧ ¬ (pred u (succ u x) = x ↔ succ u (pred u x) = x)

theorem source (u : Z → Bool) :
    let r : Vertex Z := (none, false)
    pred u r = r ∧ succ u r ≠ r ∧ pred u (succ u r) = r := by
  simp [pred, succ, active]

theorem answers (u : Z → Bool) (x : Vertex Z) :
    answer u x ↔ x ≠ (none, false) ∧ active u x.1 = true := by
  rcases x with ⟨w, j⟩
  cases h : active u w <;> cases j <;> simp [answer, pred, succ, h]

def left (b port : Bool) (x : Vertex Z) : Bool :=
  if x.1.isSome && (x.2 == port) then b else !b

def right (b : Bool) (y : Vertex W) : Bool :=
  if y.1.isSome then !b else b

def pairAt (u : Z → Bool) (v : W → Bool) (b port label : Bool)
    (x : Vertex Z) (y : Vertex W) : Prop :=
  answer u x ∧ answer v y ∧ left b port x = label ∧ right b y = label

-- This equivalence holds even when many other-colour pairs exist.
theorem named_pair (u : Z → Bool) (v : W → Bool) (b port : Bool)
    (x : Vertex Z) (y : Vertex W) :
    pairAt u v b port b x y ↔
      ∃ i, u i = true ∧ x = (some i, port) ∧ y = (none, true) := by
  rcases x with ⟨_ | i, j⟩ <;> rcases y with ⟨_ | t, k⟩ <;>
    cases b <;> cases port <;> cases j <;> cases k <;>
    simp [pairAt, answers, active, left, right]

theorem other_pair (u : Z → Bool) (v : W → Bool) (b port : Bool) :
    (∃ x y, pairAt u v b port (!b) x y) ↔ ∃ t, v t = true := by
  constructor
  · rintro ⟨x, ⟨_ | t, k⟩, _, hy, _, hr⟩
    · cases b <;> simp [right] at hr
    · exact ⟨t, ((answers _ _).mp hy).2⟩
  · rintro ⟨t, ht⟩
    exact ⟨(none, true), (some t, false), by simp [pairAt, answers, active, ht, left, right]⟩

def divergence [DecidableEq Z] (u : Z → Bool) (x : Vertex Z) : ℤ :=
  (if succ u (pred u x) = x then 1 else 0) -
  (if pred u (succ u x) = x then 1 else 0)

theorem anchor_sign [DecidableEq Z] [DecidableEq W]
    (u : Z → Bool) (v : W → Bool) (port : Bool) (i : Z) (h : u i = true) :
    divergence u (some i, port) * divergence v (none, true) =
      if port then 1 else -1 := by
  cases port <;> simp [divergence, pred, succ, active, h]

#print axioms source
#print axioms answers
#print axioms named_pair
#print axioms other_pair
#print axioms anchor_sign
end FreePairs
