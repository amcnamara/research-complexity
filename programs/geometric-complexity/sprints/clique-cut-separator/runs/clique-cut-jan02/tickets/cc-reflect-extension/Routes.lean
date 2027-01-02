import Mathlib.Data.List.Basic
import Mathlib.Tactic.Basic

namespace PairedRoutes

/-- Opposite physical colors under a fixed matching of two twin pairs. -/
theorem twist (x y a b : Bool) :
    ((x ^^ a) ≠ (y ^^ b)) ↔ y = (x ^^ ((true ^^ a) ^^ b)) := by
  cases x <;> cases y <;> cases a <;> cases b <;> decide

def fits (left right : Bool) (e : Option Bool) : Prop :=
  match e with
  | none => True
  | some b => right = (left ^^ b)

def throughPath : List (Option Bool) → Bool → Bool → Prop
  | [], x, y => y = x
  | e :: es, x, y => ∃ z, fits x z e ∧ throughPath es z y

def demand : List (Option Bool) → Option Bool
  | [] => some false
  | e :: es => do
    let a ← e
    let b ← demand es
    pure (a ^^ b)

theorem compose (e f : Option Bool) (x y : Bool) :
    (∃ z, fits x z e ∧ fits z y f) ↔
      fits x y (do let a ← e; let b ← f; pure (a ^^ b)) := by
  cases e with
  | none =>
    cases f with
    | none => simp [fits]
    | some b =>
      constructor
      · exact fun _ => trivial
      · intro _
        exact ⟨y ^^ b, trivial, by cases y <;> cases b <;> rfl⟩
  | some a =>
    cases f with
    | none => simp [fits]
    | some b =>
      cases x <;> cases y <;> cases a <;> cases b <;> simp [fits]

/-- Broken paths admit all endpoints. A complete path has one bit of demand. -/
theorem path (p : List (Option Bool)) (x y : Bool) :
    throughPath p x y ↔ fits x y (demand p) := by
  induction p generalizing x with
  | nil => cases x <;> simp [throughPath, demand, fits]
  | cons e es ih =>
    simp only [throughPath, demand, ih]
    exact compose e (demand es) x y

def ones : List Bool → ℕ
  | [] => 0
  | b :: bs => (if b then 1 else 0) + ones bs

def follow : List Bool → Bool → Bool
  | [], x => x
  | b :: bs, x => follow bs (x ^^ b)

theorem parity (p : List Bool) (x : Bool) :
    follow p x = (if ones p % 2 = 0 then x else !x) := by
  induction p generalizing x with
  | nil => simp [ones, follow]
  | cons b bs ih =>
    rw [follow, ih, ones]
    cases b
    · simp
    · by_cases h : ones bs % 2 = 0
      · have h' : (1+ones bs) % 2 ≠ 0 := by omega
        cases x <;> simp [h, h']
      · have h' : (1+ones bs) % 2 = 0 := by omega
        cases x <;> simp [h, h']

/-- The chosen terminal color returns to itself at an even layer. -/
theorem closes (p : List Bool) (x : Bool) (j : ℕ) (h : ones p = 2*j) :
    follow p x = x := by
  rw [parity, h]
  simp

#print axioms twist
#print axioms compose
#print axioms path
#print axioms parity
#print axioms closes
end PairedRoutes
