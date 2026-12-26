import Std

/-! Certificate model for simultaneous physical restrictions. A pattern
has one predicate on the owner's physical reads. Foreign requests consult
the actual pattern chosen for their owner. -/
namespace Repair

structure Table (B L E I S : Type) where
  block : B → (L → Prop) → Prop
  label : E → L
  owner : E → B
  uses : B → I → E → Prop
  valid : B → I → Prop
  pinned : E → Prop
  on : B → S → E → Prop
  foreign : ∀ b i e, valid b i → uses b i e → owner e ≠ b → pinned e
  sufficient : ∀ b i X, valid b i →
    (∀ e, uses b i e → owner e = b → X (label e)) → block b X
  cover : ∀ b X, block b X → ∃ s i, valid b i ∧
    (∀ e, owner e = b → pinned e → on b s e → X (label e)) ∧
    (∀ e, uses b i e → owner e = b ∧
      (pinned e → on b s e) ∧ (¬pinned e → X (label e)))

variable {B L E I S : Type} (t : Table B L E I S)

def guard (b : B) (s : S) (X : L → Prop) :=
  ∀ e, t.owner e = b → t.pinned e → t.on b s e → X (t.label e)

def own (b : B) (s : S) (X : L → Prop) (e : E) :=
  (t.pinned e → t.on b s e) ∧ (¬t.pinned e → X (t.label e))

def low (b : B) (s : S) (X : L → Prop) :=
  ∃ i, t.valid b i ∧ ∀ e, t.uses b i e → t.owner e = b ∧ own t b s X e

def high (b : B) (s : S) (X : L → Prop) :=
  ∃ i, t.valid b i ∧ ∀ e, t.uses b i e → t.owner e = b → own t b s X e

def between (b : B) (s : S) (g : (L → Prop) → Prop) :=
  (∀ X, low t b s X → g X) ∧ (∀ X, g X → high t b s X)

/-- No common choice of the other blocks' patterns is needed to
reconstruct an owner from arbitrary functions in its intervals. -/
theorem reconstruct (b : B) (g : S → (L → Prop) → Prop)
    (ok : ∀ s, between t b s (g s)) (X : L → Prop) :
    t.block b X ↔ ∃ s, guard t b s X ∧ g s X := by
  constructor
  · intro h
    obtain ⟨s,i,hi,hg,hx⟩ := t.cover b X h
    exact ⟨s,hg,(ok s).1 X ⟨i,hi,hx⟩⟩
  · rintro ⟨s,hg,h⟩
    obtain ⟨i,hi,hx⟩ := (ok s).2 X h
    apply t.sufficient b i X hi
    intro e he eq
    have a := hx e he eq
    by_cases p : t.pinned e
    · exact hg e eq p (a.1 p)
    · exact a.2 p

def actual (p : B → S) (b : B) (X : L → Prop) :=
  ∃ i, t.valid b i ∧ ∀ e, t.uses b i e →
    (t.pinned e → t.on (t.owner e) (p (t.owner e)) e) ∧
    (¬t.pinned e → X (t.label e))

theorem sandwich (p : B → S) (b : B) :
    between t b (p b) (actual t p b) := by
  constructor
  · rintro X ⟨i,hi,h⟩
    refine ⟨i,hi,?_⟩
    intro e he
    obtain ⟨eq,ok⟩ := h e he
    rw [eq]
    exact ok
  · rintro X ⟨i,hi,h⟩
    refine ⟨i,hi,?_⟩
    intro e he eq
    have a := h e he
    rw [eq] at a
    exact a

def graph (p : B → S) (X : B → L → Prop) :=
  ∃ b i, t.valid b i ∧ ∀ e, t.uses b i e →
    (t.pinned e → t.on (t.owner e) (p (t.owner e)) e) ∧
    (¬t.pinned e → X (t.owner e) (t.label e))

theorem joint (p : B → S) (X : B → L → Prop) :
    graph t p X ↔ ∃ b, actual t p b (X b) := by
  constructor
  · rintro ⟨b,i,hi,h⟩
    refine ⟨b,i,hi,fun e he => ⟨(h e he).1,fun free => ?_⟩⟩
    have eq : t.owner e = b := by
      exact Classical.byContradiction (fun ne => free (t.foreign b i e hi he ne))
    simpa only [eq] using (h e he).2 free
  · rintro ⟨b,i,hi,h⟩
    refine ⟨b,i,hi,fun e he => ⟨(h e he).1,fun free => ?_⟩⟩
    have eq : t.owner e = b := by
      exact Classical.byContradiction (fun ne => free (t.foreign b i e hi he ne))
    rw [eq]
    exact (h e he).2 free

/-- If choosing a cheap interpolant for every pattern were impossible,
one pattern forces every interpolant to be expensive. -/
theorem force (b : B) (cheap : ((L → Prop) → Prop) → Prop)
    (hard : ∀ g : S → (L → Prop) → Prop, (∀ s, cheap (g s)) →
      ¬(∀ X, t.block b X ↔ ∃ s, guard t b s X ∧ g s X)) :
    ∃ s, ∀ g, between t b s g → ¬cheap g := by
  classical
  apply Classical.byContradiction
  intro bad
  have all (s : S) : ∃ g, between t b s g ∧ cheap g := by
    apply Classical.byContradiction
    intro h
    exact bad ⟨s,fun g ok yes => h ⟨g,ok,yes⟩⟩
  let g := fun s => Classical.choose (all s)
  have ok (s : S) : between t b s (g s) ∧ cheap (g s) :=
    Classical.choose_spec (all s)
  exact hard g (fun s => (ok s).2) (reconstruct t b g (fun s => (ok s).1))

#print axioms reconstruct
#print axioms sandwich
#print axioms joint
#print axioms force
end Repair
