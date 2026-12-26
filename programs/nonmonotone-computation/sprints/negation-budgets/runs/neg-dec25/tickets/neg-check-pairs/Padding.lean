import Std

/-!
One new selector pair. The data coordinates include the old word and any
fresh padding. The old guard already pairs some of the data. In the application
left enumerates each remaining data coordinate exactly once. The semantic
statements work even without this last syntactic assumption.
-/
namespace PairPadding

inductive Key (I K : Type)
  | data : I → Key I K
  | partner : K → Key I K
  | mode : Key I K
  | mate : Key I K

open Key
variable {I K : Type}
abbrev Word (I K : Type) := Key I K → Prop

def inc {α : Type} (f : (α → Prop) → Prop) :=
  ∀ u v, (∀ i, u i → v i) → f u → f v

def essential {α : Type} (f : (α → Prop) → Prop) (i : α) :=
  ∃ u v, (∀ j, j ≠ i → (u j ↔ v j)) ∧ ¬u i ∧ v i ∧ ¬ f u ∧ f v

def raw (w : Word I K) := fun i : I => w (data i)
def rescue (w : Word I K) :=
  (∃ k, w (partner k)) ∨ (w mode ∧ (w mate ∨ ∃ i, w (data i)))

variable (left : K → I) (A B D : (I → Prop) → Prop)
def core (x : I → Prop) := A x ∨ (B x ∧ ¬D x)

def enlarged (w : Word I K) :=
  D (raw w) ∨ (∃ k, w (data (left k)) ∧ w (partner k)) ∨ (w mode ∧ w mate)

def out (w : Word I K) :=
  rescue w ∨ A (raw w) ∨ (B (raw w) ∧ ¬enlarged left D w)

theorem absorb (w : Word I K) :
    out left A B D w ↔ rescue w ∨ core A B D (raw w) := by
  constructor
  · rintro (r | a | ⟨b,h⟩)
    · exact Or.inl r
    · exact Or.inr (Or.inl a)
    · exact Or.inr (Or.inr ⟨b,fun d => h (Or.inl d)⟩)
  · rintro (r | a | ⟨b,h⟩)
    · exact Or.inl r
    · exact Or.inr (Or.inl a)
    · by_cases r : rescue w
      · exact Or.inl r
      refine Or.inr (Or.inr ⟨b,?_⟩)
      rintro (d | ⟨k,_,p⟩ | ⟨m,t⟩)
      · exact h d
      · exact r (Or.inl ⟨k,p⟩)
      · exact r (Or.inr ⟨m,Or.inl t⟩)

def embed (x : I → Prop) : Word I K
  | data i => x i
  | _ => False

theorem restrictCore (x : I → Prop) :
    out left A B D (embed x) ↔ core A B D x := by
  rw [absorb]
  rw [show raw (embed x : Word I K) = x from rfl]
  simp [rescue,embed]

theorem monotone (up : inc (core A B D)) : inc (out left A B D) := by
  intro u v h
  rw [absorb, absorb]
  rintro ((⟨k,p⟩ | ⟨m,t | ⟨i,p⟩⟩) | g)
  · exact Or.inl (Or.inl ⟨k,h _ p⟩)
  · exact Or.inl (Or.inr ⟨h _ m,Or.inl (h _ t)⟩)
  · exact Or.inl (Or.inr ⟨h _ m,Or.inr ⟨i,h _ p⟩⟩)
  · exact Or.inr (up _ _ (fun i => h (data i)) g)

theorem oneFlip {α : Type} (f : (α → Prop) → Prop) (i : α) (u : α → Prop)
    (off : ¬ u i) (lo : ¬ f u) (hi : f (fun j => j = i ∨ u j)) :
    essential f i := by
  refine ⟨u,_,fun j h => ?_,off,Or.inl rfl,lo,hi⟩
  simp [h]

theorem allEssential (zero : ¬core A B D (fun _ => False)) (i : Key I K) :
    essential (out left A B D) i := by
  have f : raw (fun _ : Key I K => False) = (fun _ => False) := rfl
  have m : raw (fun j : Key I K => j = mode) = (fun _ => False) := by
    funext x
    simp [raw]
  have t : raw (fun j : Key I K => j = mate) = (fun _ => False) := by
    funext x
    simp [raw]
  cases i with
  | data x =>
    apply oneFlip _ _ (fun j => j = mode) <;> simp [absorb,rescue,m,zero]
  | partner k =>
    apply oneFlip _ _ (fun _ => False)
    · simp
    · simp [absorb,rescue,f,zero]
    · rw [absorb]
      exact Or.inl (Or.inl ⟨k,Or.inl rfl⟩)
  | mode =>
    apply oneFlip _ _ (fun j => j = mate) <;> simp [absorb,rescue,t,zero]
  | mate =>
    apply oneFlip _ _ (fun j => j = mode) <;> simp [absorb,rescue,m,zero]

#print axioms absorb
#print axioms restrictCore
#print axioms monotone
#print axioms allEssential
end PairPadding
