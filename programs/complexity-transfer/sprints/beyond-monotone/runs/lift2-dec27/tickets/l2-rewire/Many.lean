import Network
import Dispatch

namespace Rewire.Many
open Rewire

variable {I : Type}

/-- At the chosen leaf, toggle two exterior coordinates in a square.
    Flip the matching address at the last corner. -/
theorem square (p a b : Bool) :
    (p || (p ^^ a) || (p ^^ b) || !(p ^^ a ^^ b)) = true := by
  revert p a b
  decide

structure Word (I : Type) where
  p : I → Prop
  d : I → Prop
  q : I → Prop
  tree : Prop
  check : Prop

namespace Word
variable (x : Word I)

def h := x.check ∧ ∀ i, x.q i
def live (_ : I) := ¬ x.h
def present (i : I) := x.p i ∨ x.q i
def useAt (r : I → Prop) (i : I) := r i ∧ x.present i
def first (r : I → Prop) := ∀ i, x.q i ∨ x.useAt r i
def second (r : I → Prop) := x.tree ∧ ∃ i, x.d i ∧ x.useAt r i

def Pos := ∀ i, x.present i
def Neg := x.tree → x.h ∧ ∀ i, x.d i → ¬ x.p i

theorem positive (hx : x.Pos) : x.first x.live ∧ x.first x.p := by
  constructor
  · intro i
    by_cases a : x.q i
    · exact .inl a
    · exact .inr ⟨fun h => a (h.2 i),hx i⟩
  · intro i
    rcases hx i with p | q
    · exact .inr ⟨p,hx i⟩
    · exact .inl q

theorem negative (hx : x.Neg) : ¬ x.second x.live ∧ ¬ x.second x.p := by
  constructor
  · rintro ⟨g,i,_,r,_⟩
    exact r (hx g).1
  · rintro ⟨g,i,d,p,_⟩
    exact (hx g).2 i d p

def Row (i : I) := x.Pos ∧ ¬ x.q i ∧ ¬ x.tree
def Column (i : I) := x.tree ∧ x.d i ∧ ∀ j, x.q j

theorem uniformRow (i : I) (hx : x.Row i) :
    ¬ x.first (fun _ => False) ∧ ¬ x.second (fun _ => False) ∧
    x.first (fun _ => True) := by
  exact ⟨fun h => (h i).elim hx.2.1 (fun s => s.1),fun h => hx.2.2 h.1,
    fun j => .inr ⟨trivial,hx.1 j⟩⟩

theorem uniformColumn (i : I) (hx : x.Column i) :
    x.first (fun _ => True) ∧ x.second (fun _ => True) := by
  exact ⟨fun j => .inl (hx.2.2 j), hx.1, i, hx.2.1, trivial, .inr (hx.2.2 i)⟩

noncomputable def bit (p : Prop) : Bool := by
  classical
  exact decide p

theorem isTrue (p : Prop) : bit p = true ↔ p := by
  simp [bit]

noncomputable def result (r : I → Prop) (f : List Gate) (read : Nat) (ports : Env) :=
  run f (mask (bit (x.first r)) (bit (x.second r)) ports) read

theorem savedLow (i : I) (hx : x.Row i) (r : I → Prop) (h : ¬ r i)
    (f : List Gate) (ports : Env) :
    (∀ read, x.result r f read ports = false) := by
  have a : ¬ x.first r := fun first => h (((first i).resolve_left hx.2.1).1)
  have b : ¬ x.second r := fun second => hx.2.2 second.1
  have flat : mask (bit (x.first r)) (bit (x.second r)) ports = fun _ => false := by
    funext u
    simp [mask, bit, a, b]
  intro read
  unfold result
  rw [flat, uniform]

theorem savedHigh (i : I) (hx : x.Column i) (r : I → Prop) (h : r i)
    (f : List Gate) (ports : Env) :
    (∀ read, x.result r f read ports = true) := by
  have b : x.second r := ⟨hx.1,i,hx.2.1,h,.inr (hx.2.2 i)⟩
  have flat : mask (bit (x.first r)) (bit (x.second r)) ports = fun _ => true := by
    funext u
    simp [mask, bit, b]
  intro read
  unfold result
  rw [flat, uniform]

theorem needsRow (i : I) (hx : x.Row i) (r : I → Prop)
    (f : List Gate) (read : Nat) (ports : Env)
    (ok : x.result r f read ports = true) : r i := by
  have no : bit (x.second r) = false := by
    cases b : bit (x.second r) with
    | false => rfl
    | true => exact False.elim (hx.2.2 (((isTrue _).mp b).1))
  unfold result at ok
  rw [no] at ok
  have a := (isTrue _).mp (needsA f read ports _ ok)
  exact ((a i).resolve_left hx.2.1).1

theorem needsColumn (i : I) (hx : x.Column i) (r : I → Prop)
    (f : List Gate) (read : Nat) (ports : Env)
    (ok : x.result r f read ports = false) : ¬ r i := by
  intro ri
  have b : x.second r := ⟨hx.1,i,hx.2.1,ri,.inr (hx.2.2 i)⟩
  have bad := needsLowB f read ports _ _ ok
  rw [(isTrue _).mpr b] at bad
  contradiction

end Word

theorem interpolate (a low high : Bool) (mono : low = true → high = true) :
    (low || (a && high)) = (if a then high else low) := by
  revert a low high
  decide

theorem duplicate {k : Nat} (color : Fin (k+1) → Fin k) :
    ∃ i j, i ≠ j ∧ color i = color j := by
  classical
  have picks : ∀ c, ∃ i, (∃ j, color j = c) → color i = c := by
    intro c
    by_cases h : ∃ j, color j = c
    · exact ⟨h.choose,fun _ => h.choose_spec⟩
    · exact ⟨0,fun no => False.elim (h no)⟩
  let rep := fun c => (picks c).choose
  obtain ⟨j,hj⟩ := EntryDispatch.missing k rep
  exact ⟨rep (color j), j, hj _, (picks _).choose_spec ⟨j,rfl⟩⟩

/-- For any assignment of k signal addresses and any joint list of new
    gates, a colliding color separates an entire crossed source. The last
    two hypotheses are the pointwise old-wire comparisons in the proof.
    The same program and output address work after the stated projection. -/
theorem crossed {k : Nat} {A B : Type}
    (color : Fin (k+1) → Fin k) (address : Fin k → Nat)
    (net f : List Gate) (read : Nat)
    (X : Fin (k+1) → A → Word (Fin (k+1))) (Y : Fin (k+1) → B → Word (Fin (k+1)))
    (portsX libX : Fin (k+1) → A → Env) (portsY libY : Fin (k+1) → B → Env)
    (afterX : Fin (k+1) → Fin (k+1) → A → Env)
    (afterY : Fin (k+1) → Fin (k+1) → B → Env)
    (row : ∀ i a, (X i a).Row i) (col : ∀ j b, (Y j b).Column j)
    (yes : ∀ i a, (X i a).result (fun l =>
      run net (libX i a) (address (color l)) = true) f read (portsX i a) = true)
    (no : ∀ j b, (Y j b).result (fun l =>
      run net (libY j b) (address (color l)) = true) f read (portsY j b) = false)
    (up : ∀ i j, i ≠ j → ∀ a, Below (libX i a) (afterX i j a))
    (down : ∀ i j, i ≠ j → ∀ b, Below (afterY i j b) (libY j b)) :
    ∃ i j, i ≠ j ∧ color i = color j ∧
      (∀ a, run net (afterX i j a) (address (color i)) = true) ∧
      (∀ b, run net (afterY i j b) (address (color i)) = false) := by
  obtain ⟨i,j,ne,eq⟩ := duplicate color
  refine ⟨i,j,ne,eq,substitute net _ (libX i) _ (libY j) _ (up i j ne) (down i j ne) ?_ ?_⟩
  · intro a
    exact Word.needsRow _ i (row i a) _ _ _ _ (yes i a)
  · intro b
    rw [eq]
    have bad := Word.needsColumn _ j (col j b) _ _ _ _ (no j b)
    cases h : run net (libY j b) (address (color j)) with
    | true => exact False.elim (bad h)
    | false => rfl

#print axioms square
#print axioms Word.positive
#print axioms Word.negative
#print axioms Word.uniformRow
#print axioms Word.uniformColumn
#print axioms Word.savedLow
#print axioms Word.savedHigh
#print axioms interpolate
#print axioms Word.needsRow
#print axioms Word.needsColumn
#print axioms duplicate
#print axioms crossed
end Rewire.Many
