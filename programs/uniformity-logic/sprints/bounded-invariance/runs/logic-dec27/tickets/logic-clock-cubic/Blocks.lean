import Mathlib.Logic.Equiv.Defs
import Mathlib.Tactic.Tauto

/- One physical permutation presents two partial involutions. Missing
   neighbors are written as stays. This file works on the set of cells. -/
namespace CubicClock

variable {C : Type}

def Band (f g : C → C) (x y : C) : Prop := y = x ∨ y = f x ∨ y = g x

def Presents (s : Equiv.Perm C) (f g : C → C) : Prop :=
  ∀ x y, Band s s.symm x y ↔ Band f g x y

def Flips (p r : C → Bool) (f : C → C) : Prop :=
  ∀ x, f x ≠ x → p (f x) = (!p x) ∧ r (f x) = r x

theorem Presents.swap {s : Equiv.Perm C} {f g : C → C} (a : Presents s f g) :
    Presents s g f := by
  intro x y
  rw [a]
  exact or_congr Iff.rfl or_comm

theorem backtrack {s : Equiv.Perm C} {f g : C → C} {p r : C → Bool}
    (a : Presents s f g) (h : Flips p r f) (v : Flips r p g) :
    ∀ x, f (f x) = x := by
  intro x
  by_cases fix : f x = x
  · rw [fix, fix]
  have back : Band s s.symm (f x) x := by
    have step := (a x (f x)).mpr (Or.inr (Or.inl rfl))
    rcases step with e | e | e
    · exact (fix e).elim
    · exact Or.inr (Or.inr (by rw [e, s.symm_apply_apply]))
    · exact Or.inr (Or.inl (by rw [e, s.apply_symm_apply]))
  rcases (a _ _).mp back with e | e | e
  · exact (fix e.symm).elim
  · exact e.symm
  · have ng : g (f x) ≠ f x := by rw [← e]; exact Ne.symm fix
    have bad := (v _ ng).2.trans (h x fix).1
    rw [← e] at bad
    cases px : p x <;> simp [px] at bad

/-- Read the forward direction by the source bit and the backward
    direction by the other bit. -/
def move (X : Bool → C → C) (p : C → Bool) (x : C) : C := X (p x) x

def rev (X : Bool → C → C) (p : C → Bool) (x : C) : C := X (!p x) x

theorem inverses {X Y : Bool → C → C} {s : Bool → Equiv.Perm C}
    {p r : C → Bool} (a : ∀ i, Presents (s i) (X i) (Y i))
    (h : ∀ i, Flips p r (X i)) (v : ∀ i, Flips r p (Y i)) (x : C) :
    (move X p x ≠ x → rev X p (move X p x) = x) ∧
    (rev X p x ≠ x → move X p (rev X p x) = x) := by
  have twice (i) := backtrack (a i) (h i) (v i) x
  constructor
  · intro changed
    unfold rev move
    rw [(h (p x) x changed).1, Bool.not_not]
    exact twice _
  · intro changed
    unfold move rev
    rw [(h (!p x) x changed).1]
    exact twice _

def Physical (s : Bool → Equiv.Perm C) (x y : C) :=
  ∃ i, Band (s i) (s i).symm x y

def Logical (X Y : Bool → C → C) (p r : C → Bool) (x y : C) :=
  Band (move X p) (rev X p) x y ∨ Band (move Y r) (rev Y r) x y

theorem sameEdges {X Y : Bool → C → C} {s : Bool → Equiv.Perm C}
    (a : ∀ i, Presents (s i) (X i) (Y i)) (p r : C → Bool) :
    Physical s = Logical X Y p r := by
  funext x y
  apply propext
  have step (i) := a i x y
  unfold Physical Logical
  rw [Bool.exists_bool, step false, step true]
  unfold Band move rev
  cases p x <;> cases r x <;> simp only [Bool.not_false, Bool.not_true] <;> tauto

def Connected (R : C → C → Prop) : Prop :=
  ∀ A : C → Prop, (∃ x, A x) → (∀ x y, A x → R x y → A y) → ∀ x, A x

theorem sameConnected {X Y : Bool → C → C} {s : Bool → Equiv.Perm C}
    (a : ∀ i, Presents (s i) (X i) (Y i)) (p r : C → Bool) :
    Connected (Physical s) ↔ Connected (Logical X Y p r) := by
  rw [sameEdges a p r]

#print axioms backtrack
#print axioms inverses
#print axioms sameEdges
#print axioms sameConnected

section Completion
variable [DecidableEq C] {p r : C → Bool} {f g : C → C}

/-- On a square choose the horizontal edge at equal bits. If only
    one edge survives, use that edge in both directions. -/
def turn (f g : C → C) (t : C → Bool) (x : C) :=
  if f x = x then g x else if g x = x then f x else if t x then f x else g x

def Toggles (f : C → C) (t : C → Bool) : Prop :=
  ∀ x, f x ≠ x → t (f x) = (!t x)

omit [DecidableEq C] in
theorem toggle (ch : Flips p r f) : Toggles f (fun x => p x == r x) := by
  intro x hx
  dsimp only
  rw [(ch x hx).1, (ch x hx).2]
  cases p x <;> cases r x <;> decide

theorem rotateUndo {t : C → Bool}
    (ff : ∀ x, f (f x) = x) (gg : ∀ x, g (g x) = x)
    (fg : ∀ x, f (g x) = g (f x)) (u : Toggles f t) (v : Toggles g t) (x : C) :
    turn g f t (turn f g t x) = x := by
  by_cases a : f x = x
  · have atg : f (g x) = g x := by rw [fg x, a]
    simp [turn, a, atg, gg]
    exact Eq.symm
  have nf : x ≠ f x := Ne.symm a
  by_cases b : g x = x
  · have atf : g (f x) = f x := by rw [← fg x, b]
    simp [turn, a, b, atf, ff]
  have ng : x ≠ g x := Ne.symm b
  have atg : f (g x) ≠ g x := by
    intro e
    rw [fg x] at e
    have eq := congrArg g e
    rw [gg, gg] at eq
    exact a eq
  have atf : g (f x) ≠ f x := by
    intro e
    rw [← fg x] at e
    have eq := congrArg f e
    rw [ff, ff] at eq
    exact b eq
  cases d : t x <;> simp [turn, a, b, d, u x a, v x b, atg, atf, ff, gg, nf, ng]

theorem complete (ff : ∀ x, f (f x) = x) (gg : ∀ x, g (g x) = x)
    (fg : ∀ x, f (g x) = g (f x)) (h : Flips p r f) (v : Flips r p g) :
    ∃ s : Equiv.Perm C, Presents s f g := by
  let t (x : C) := p x == r x
  have u : Toggles f t := toggle h
  have w : Toggles g t := by
    have eq : t = fun x => r x == p x := by
      funext x
      unfold t
      cases p x <;> cases r x <;> decide
    rw [eq]
    exact toggle v
  let s : Equiv.Perm C := ⟨turn f g t, turn g f t, rotateUndo ff gg fg u w,
    rotateUndo gg ff (fun x => (fg x).symm) w u⟩
  refine ⟨s, ?_⟩
  intro x y
  change Band (turn f g t) (turn g f t) x y ↔ _
  unfold Band turn
  by_cases a : f x = x <;> by_cases b : g x = x <;>
    cases c : t x <;> simp [a,b,c] <;> tauto

#print axioms rotateUndo
#print axioms complete
end Completion

end CubicClock
