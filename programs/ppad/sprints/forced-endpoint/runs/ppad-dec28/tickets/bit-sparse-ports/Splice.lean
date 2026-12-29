import Std

/- Splice exact directed copies, one per actual perimeter incidence.
   The direction 'true' requests a successor, 'false' a predecessor.
   A missing edge is none. Isolates have both directions missing. -/
namespace Splice

variable {P X : Type}

def Hole {A : Type} (f : Bool → A → Option A) (d : Bool) (x : A) : Prop :=
  f d x = none ∧ f (!d) x ≠ none

structure System (P X : Type) where
  root : X
  inlet : P
  core : P → Bool → X → Option X
  across : P → Option P
  pair : P → Option P
  reverse : ∀ p d x y, core p d x = some y → core p (!d) y = some x
  inlet_root : Hole (core inlet) false root
  exterior : ∀ p, across p = none ↔ p = inlet
  shared : ∀ p q, across p = some q → across q = some p ∧
    ∀ d, Hole (core p) d root → Hole (core q) (!d) root
  matched : ∀ p q, pair p = some q → pair q = some p ∧
    ∀ d x, core q d x = core p (!d) x

inductive State (P X : Type) where
  | start
  | port (p : P) (x : X)

namespace System
open State

variable [DecidableEq X] (s : System P X)

def join (p : P) (x : X) : Option (State P X) :=
  if x = s.root then some (match s.across p with
    | none => start
    | some q => port q s.root)
  else (s.pair p).map (fun q => port q x)

def step (d : Bool) : State P X → Option (State P X)
  | start => if d then some (port s.inlet s.root) else none
  | port p x =>
    match s.core p d x with
    | some y => some (port p y)
    | none => if (s.core p (!d) x).isSome then s.join p x else none

theorem fill {d : Bool} {p : P} {x : X} (hole : Hole (s.core p) d x) :
    s.step d (port p x) = s.join p x := by
  obtain ⟨no,yes⟩ := hole
  cases e : s.core p (!d) x with
  | none => exact (yes e).elim
  | some y => simp [step,no,e]

theorem copy {d : Bool} {p : P} {x y : X} (e : s.core p d x = some y) :
    s.step d (port p x) = some (port p y) := by simp [step,e]

theorem source :
    s.step false start = none ∧
    s.step true start = some (port s.inlet s.root) ∧
    s.step false (port s.inlet s.root) = some start := by
  exact ⟨rfl,rfl,by rw [fill s s.inlet_root]; simp [join, (s.exterior _).mpr rfl]⟩

theorem joined {p : P} {d : Bool} {x : X} {v : State P X}
    (hole : Hole (s.core p) d x) (e : s.join p x = some v) :
    s.step (!d) v = some (port p x) := by
  by_cases root : x = s.root
  · subst x
    cases link : s.across p with
    | none =>
      have := (s.exterior _).mp link
      subst p
      simp [join,link] at e
      subst v
      cases d with
      | false => rfl
      | true => exact (s.inlet_root.2 hole.1).elim
    | some q =>
      obtain ⟨back, opp⟩ := s.shared p q link
      simp [join,link] at e
      subst v
      rw [s.fill (opp d hole)]
      simp [join,back]
  · cases link : s.pair p with
    | none => simp [join,root,link] at e
    | some q =>
      obtain ⟨back, opp⟩ := s.matched p q link
      simp [join,root,link] at e
      subst v
      have h : Hole (s.core q) (!d) x := by
        simp only [Hole, opp, Bool.not_not]
        exact hole
      rw [s.fill h]
      simp [join,root,back]

/-- Includes all copy edges and both kinds of joins. -/
theorem reciprocal (d : Bool) (u v : State P X) (e : s.step d u = some v) :
    s.step (!d) v = some u := by
  cases u with
  | start =>
    cases d with
    | false => contradiction
    | true =>
      simp [step] at e
      subst v
      exact s.source.2.2
  | port p x =>
    cases dir : s.core p d x with
    | some y =>
      rw [s.copy dir] at e
      cases e
      exact s.copy (s.reverse _ _ _ _ dir)
    | none =>
      by_cases iso : s.core p (!d) x = none
      · simp [step,dir,iso] at e
      have hole : Hole (s.core p) d x := ⟨dir,iso⟩
      rw [s.fill hole] at e
      exact s.joined hole e

/-- Every surviving nonzero endpoint is precisely an unmatched port
    carrying a nonroot endpoint of its oriented copy, with no extras. -/
theorem ends (p : P) (d : Bool) (x : X) :
    Hole s.step d (port p x) ↔
      Hole (s.core p) d x ∧ x ≠ s.root ∧ s.pair p = none := by
  have bare : s.join p x = none ↔ x ≠ s.root ∧ s.pair p = none := by
    by_cases h : x = s.root
    · simp [join,h]
    · simp [join,h]
  cases dir : s.core p d x with
  | some y => simp [Hole, s.copy dir, dir]
  | none =>
    cases rev : s.core p (!d) x with
    | none => simp [Hole,step,dir,rev]
    | some y =>
      have hole : Hole (s.core p) d x := ⟨dir,by simp [rev]⟩
      rw [Hole, s.fill hole, s.copy rev]
      simp [bare,hole]

end System
end Splice

#print axioms Splice.System.source
#print axioms Splice.System.reciprocal
#print axioms Splice.System.ends
