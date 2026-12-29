import Std

/- A marked AND is read in negative polarity, a marked OR in positive.
   A port predicate says that this input forces the gate. Absent ports
   are identically false. Earlier marked gates may be shared freely. -/
namespace MarkedCut

variable {S V P : Type}
abbrev Word (S V : Type) := S → V
abbrev Ports (S V P : Type) := Nat → P → Word S V → Prop
abbrev Supports (S P : Type) := Nat → P → S → Prop

def forced (f : Ports S V P) (g : Nat) (x : Word S V) : Prop :=
  ∃ p, f g p x

def Local (f : Ports S V P) (U : Supports S P) : Prop :=
  ∀ g p x y, (∀ s, U g p s → x s = y s) →
    (∀ j, j < g → (forced f j x ↔ forced f j y)) → (f g p x ↔ f g p y)

def Common (f : Ports S V P) (a b : Word S V) : Prop :=
  ∀ g, (∃ p, f g p a ∧ f g p b) ∨ (¬forced f g a ∧ ¬forced f g b)

inductive Reach (U : Supports S P) (a b : Word S V) (src : S) : S → Prop
  | start (h : a src ≠ b src) : Reach U a b src src
  | step {s t : S} {g : Nat} {p : P} (r : Reach U a b src s)
      (hs : U g p s) (ht : U g p t) (h : a t ≠ b t) : Reach U a b src t

variable {U : Supports S P} {a b : Word S V} {src : S} {f : Ports S V P}

noncomputable def splice (U : Supports S P) (a b : Word S V) (src : S) : Word S V := by
  classical
  exact fun s => if Reach U a b src s then b s else a s

theorem one_side (g : Nat) (p : P) :
    (∀ t, U g p t → splice U a b src t = a t) ∨
    (∀ t, U g p t → splice U a b src t = b t) := by
  classical
  by_cases h : ∃ s, U g p s ∧ Reach U a b src s
  · obtain ⟨s, hs, r⟩ := h
    right
    intro t ht
    by_cases he : a t = b t
    · simp [splice, he]
    · simp [splice, Reach.step r hs ht he]
  · left
    intro t ht
    have hn : ¬ Reach U a b src t := fun r => h ⟨t, ht, r⟩
    simp [splice, hn]

theorem preserve (l : Local f U) (c : Common f a b) (g : Nat) :
    (forced f g (splice U a b src) ↔ forced f g a) ∧
    (forced f g (splice U a b src) ↔ forced f g b) := by
  induction g using Nat.strongRecOn with
  | ind g ih =>
    have h (p : P) :
        (f g p (splice U a b src) ↔ f g p a) ∨
        (f g p (splice U a b src) ↔ f g p b) := by
      rcases one_side (src := src) (U := U) (a := a) (b := b) g p with ha|hb
      · exact .inl (l g p _ _ ha fun j hj => (ih j hj).1)
      · exact .inr (l g p _ _ hb fun j hj => (ih j hj).2)
    rcases c g with ⟨p, ha, hb⟩|⟨ha,hb⟩
    · have ok : forced f g (splice U a b src) :=
        ⟨p, (h p).elim (fun e => e.mpr ha) (fun e => e.mpr hb)⟩
      exact ⟨iff_of_true ok ⟨p,ha⟩, iff_of_true ok ⟨p,hb⟩⟩
    · have no : ¬forced f g (splice U a b src) := by
        rintro ⟨p, hp⟩
        exact (h p).elim (fun e => ha ⟨p, e.mp hp⟩) (fun e => hb ⟨p, e.mp hp⟩)
      exact ⟨iff_of_false no ha, iff_of_false no hb⟩

/- Soundness applies to every witness with the public bits of b.
   Neither the soundness assumption nor the port rule requires that
   the splice follow any encoder. The final mark tests acceptance. -/
theorem must_connect {public : S → Prop} {dst : S} {last : Nat}
    (l : Local f U) (c : Common f a b) (ok : forced f last a)
    (input : a src ≠ b src) (others : ∀ s, public s → s ≠ src → a s = b s)
    (changed : a dst ≠ b dst)
    (sound : ∀ x, (∀ s, public s → x s = b s) → forced f last x → x dst = b dst) :
    Reach U a b src dst := by
  classical
  have hp : ∀ s, public s → splice U a b src s = b s := by
    intro s hs
    by_cases h : s = src
    · subst s
      simp [splice, Reach.start input]
    · simp [splice, others s hs h]
  have out := sound _ hp ((preserve (src := src) l c last).1.mpr ok)
  apply Classical.byContradiction
  intro hn
  exact changed (by simpa [splice, hn] using out)

#print axioms one_side
#print axioms preserve
#print axioms must_connect
end MarkedCut
