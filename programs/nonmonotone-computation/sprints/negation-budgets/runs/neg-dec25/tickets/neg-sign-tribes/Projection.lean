import Std

/- Full guard recovery. Coordinates ignored by the lifted guard may carry
raw copies. The size and finite graph arguments are separate. -/
namespace Projection

abbrev Word (I : Type) := I → Prop
variable {I J : Type}

def le (x y : Word I) := ∀ i, x i → y i
def inc (f : Word I → Word J) := ∀ x y, le x y → le (f x) (f y)
def pos (g : Word I → Prop) := ∀ x y, le x y → g x → g y

inductive Tag (I : Type) where
  | bit (i : I)
  | off
  | on

def copy (l : J → Tag I) (x : Word I) : Word J :=
  fun j => match l j with
    | .bit i => x i
    | .off => False
    | .on => True

theorem copyInc (l : J → Tag I) : inc (copy l) := by
  intro x y h j
  unfold copy
  cases l j
  · exact h _
  · exact id
  · exact id

def atom (i : I) : Word I := fun a => a = i
def co (i : I) : Word I := fun a => a ≠ i

/- Extract a label even if the encoding itself is not a projection. -/
noncomputable def supplier (E : Word I → Word J) (j : J) : Tag I := by
  classical
  exact if many : ∃ a b, a ≠ b ∧ E (atom a) j ∧ E (atom b) j then Tag.on
    else if some : ∃ a, E (atom a) j then Tag.bit (Classical.choose some)
    else Tag.off

theorem between (E : Word I → Word J) (up : inc E) (x : Word I) (i : I) :
    (x i → le (E (atom i)) (copy (supplier E) x)) ∧
    (¬ x i → le (copy (supplier E) x) (E (co i))) := by
  classical
  have pass : ∀ a, a ≠ i → le (E (atom a)) (E (co i)) := by
    intro a ne
    apply up
    rintro b (rfl : b = a)
    exact ne
  constructor
  · intro hx j h
    by_cases many : ∃ a b, a ≠ b ∧ E (atom a) j ∧ E (atom b) j
    · simp [copy,supplier,many]
    have one : ∃ a, E (atom a) j := ⟨i,h⟩
    have eq : Classical.choose one = i :=
      Classical.byContradiction fun ne => many ⟨_,_,ne,Classical.choose_spec one,h⟩
    simpa [copy,supplier,many,one,eq] using hx
  · intro hx j h
    by_cases many : ∃ a b, a ≠ b ∧ E (atom a) j ∧ E (atom b) j
    · obtain ⟨a,b,ne,ha,hb⟩ := many
      by_cases e : a = i
      · subst i
        exact pass b (Ne.symm ne) j hb
      · exact pass a e j ha
    by_cases one : ∃ a, E (atom a) j
    · have yes : x (Classical.choose one) := by simpa [copy,supplier,many,one] using h
      apply pass (Classical.choose one) _ j (Classical.choose_spec one)
      intro e
      exact hx (e ▸ yes)
    · simp [copy,supplier,many,one] at h

theorem necessary (G : Word I → Prop) (C : Word J → Prop)
    (E : Word I → Word J) (D : Word J → Word I)
    (up : inc E) (rise : inc D) (left : ∀ x, D (E x) = x)
    (guard : ∀ z, G (D z) ↔ C z) (x : Word I) :
    G x ↔ C (copy (supplier E) x) := by
  classical
  rw [← guard]
  have eq : D (copy (supplier E) x) = x := by
    funext i
    apply propext
    obtain ⟨lo,hi⟩ := between E up x i
    constructor
    · intro h
      apply Classical.byContradiction
      intro absent
      have bad := rise _ _ (hi absent) i h
      rw [left] at bad
      exact bad rfl
    · intro h
      apply rise _ _ (lo h) i
      rw [left]
      exact rfl
  rw [eq]

variable (l : J → Tag I) (C : Word J → Prop)

def low (z : Word J) : Word I :=
  fun i => (∀ j, l j = Tag.on → z j) ∧ (∀ j, l j = Tag.bit i → z j)

def high (z : Word J) : Word I :=
  fun i => (∃ j, l j = Tag.off ∧ z j) ∨ (∃ j, l j = Tag.bit i ∧ z j)

def recover (z : Word J) : Word I :=
  fun i => low l z i ∨ (C z ∧ high l z i)

theorem increasing (h : pos C) : inc (recover l C) := by
  rintro x y up i (⟨all,copies⟩ | ⟨g,(⟨j,e,p⟩ | ⟨j,e,p⟩)⟩)
  · exact Or.inl ⟨fun j e => up _ (all j e),fun j e => up _ (copies j e)⟩
  · exact Or.inr ⟨h _ _ up g,Or.inl ⟨j,e,up _ p⟩⟩
  · exact Or.inr ⟨h _ _ up g,Or.inr ⟨j,e,up _ p⟩⟩

theorem recovers (seen : ∀ i, ∃ j, l j = Tag.bit i) (x : Word I) :
    recover l C (copy l x) = x := by
  funext i
  apply propext
  constructor
  · rintro (⟨_,yes⟩ | ⟨_,(⟨j,e,p⟩ | ⟨j,e,p⟩)⟩)
    · obtain ⟨j,e⟩ := seen i
      simpa [copy,e] using yes j e
    · simp [copy,e] at p
    · simpa [copy,e] using p
  · intro h
    exact Or.inl ⟨fun j e => by simp [copy,e],fun j e => by simp [copy,e,h]⟩

theorem preserves (G : Word I → Prop) (up : pos G) (grow : pos C)
    (zero : ¬ G (fun _ => False)) (one : G (fun _ => True))
    (projects : ∀ x, G x ↔ C (copy l x)) (z : Word J) :
    G (recover l C z) ↔ C z := by
  classical
  constructor
  · intro yes
    by_cases active : C z
    · exact active
    have all : ∀ j, l j = Tag.on → z j := by
      intro j e
      apply Classical.byContradiction
      intro no
      apply zero
      apply up _ _ _ yes
      rintro i (⟨a,_⟩ | ⟨h,_⟩)
      · exact no (a j e)
      · exact active h
    apply grow _ _ _ ((projects _).mp yes)
    intro j h
    unfold copy at h
    cases e : l j with
    | bit i =>
      rw [e] at h
      rcases (show recover l C z i from h) with ⟨_,a⟩ | ⟨a,_⟩
      · exact a j e
      · exact (active a).elim
    | off =>
      rw [e] at h
      exact False.elim h
    | on => exact all j e
  · intro active
    by_cases bad : ∃ j, l j = Tag.off ∧ z j
    · exact up _ _ (fun _ _ => Or.inr ⟨active,Or.inl bad⟩) one
    apply (projects _).mpr
    apply grow _ _ _ active
    intro j h
    unfold copy
    cases e : l j with
    | bit i => exact Or.inr ⟨active,Or.inr ⟨j,e,h⟩⟩
    | off => exact bad ⟨j,e,h⟩
    | on => exact True.intro

#print axioms copyInc
#print axioms necessary
#print axioms increasing
#print axioms recovers
#print axioms preserves
end Projection
