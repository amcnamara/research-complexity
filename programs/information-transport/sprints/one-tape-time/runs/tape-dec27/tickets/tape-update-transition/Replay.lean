import Std

/- Replacing just one local window. A PC includes all private scratch,
   the physical head position (part of q), and the suffix cursor. True
   selects the tile being pasted, false its entire complement. A local
   step reads and writes only its selected store. The transition relation
   can restrict the selection by the old head position. -/
namespace LookupReplay

abbrev Word := Nat → Option Bool

structure PC (Q : Type) where
  q : Q
  i : Nat

abbrev Rule (Q S : Type) :=
  Bool → Q → S → Option Bool → Q → S → Bool → Prop

variable {Q S : Type} {M : Rule Q S}
variable {x y : Word} {side : Bool} {u v : PC Q} {a b : S}

/-- A stretch on one side of the boundary. The step moving out of
    that side belongs to it. The cursor stays put or advances by one. -/
inductive Stretch (M : Rule Q S) (x : Word) (side : Bool) :
    PC Q → S → PC Q → S → Prop
  | done {u a} : Stretch M x side u a u a
  | more {u a q' a' inc v b}
      (step : M side u.q a (x u.i) q' a' inc)
      (tail : Stretch M x side ⟨q', u.i + inc.toNat⟩ a' v b) :
      Stretch M x side u a v b

theorem mono (p : Stretch M x side u a v b) : u.i ≤ v.i := by
  induction p with
  | done => exact Nat.le_refl _
  | @more u a q' a' inc v b step tail ih =>
    exact Nat.le_trans (Nat.le_add_right _ inc.toNat) ih

/-- The right endpoint is closed even if the cursor never advances. -/
theorem reread (p : Stretch M x side u a v b)
    (keep : ∀ i, u.i ≤ i → i ≤ v.i → y i = x i) :
    Stretch M y side u a v b := by
  induction p with
  | done => exact .done
  | @more u a q' a' inc v b step tail ih =>
    have endOK : u.i ≤ v.i := Nat.le_trans (Nat.le_add_right _ inc.toNat) (mono tail)
    apply Stretch.more (by rw [keep u.i (Nat.le_refl _) endOK]; exact step)
    apply ih
    intro i lo hi
    exact keep i (Nat.le_trans (Nat.le_add_right _ inc.toNat) lo) hi

/-- One element per donated visit or gap. Internal steps, durations
    and store contents of the two paths need not agree. -/
abbrev Cuts (Q : Type) := List (Bool × PC Q)

inductive Run (M : Rule Q S) (x : Word) :
    PC Q → S → S → Cuts Q → S → S → Prop
  | stop {u a b} : Run M x u a b [] a b
  | inside {u a b v a' cuts l r}
      (p : Stretch M x true u a v a')
      (tail : Run M x v a' b cuts l r) :
      Run M x u a b ((true,v)::cuts) l r
  | outside {u a b v b' cuts l r}
      (p : Stretch M x false u b v b')
      (tail : Run M x v a b' cuts l r) :
      Run M x u a b ((false,v)::cuts) l r

def matchCuts (x y : Word) (takeD : Nat → Bool) : PC Q → Cuts Q → Prop
  | _, [] => True
  | u, (d,v)::cs =>
    (∀ i, u.i ≤ i → i < v.i → takeD i = d) ∧ x v.i = y v.i ∧
      matchCuts x y takeD v cs

def mix (takeD : Nat → Bool) (x y : Word) : Word :=
  fun i => if takeD i then x i else y i

variable {c d e f g h : S} {cs : Cuts Q} {takeD : Nat → Bool}

/-- Only the chosen tile comes from x. The remainder of the tape
    follows y across all gaps. -/
theorem paste (donor : Run M x u a b cs c d)
    (base : Run M y u e f cs g h) (ok : matchCuts x y takeD u cs) :
    Run M (mix takeD x y) u a f cs c h := by
  induction donor generalizing e f with
  | stop => cases base; exact .stop
  | @inside u a b v a' cs l r p tail ih =>
    cases base with
    | inside _ rest =>
      rw [matchCuts] at ok
      refine .inside (reread p ?_) (ih rest ok.2.2)
      intro i lo hi
      rcases Nat.lt_or_eq_of_le hi with lt | eq
      · simp [mix, ok.1 i lo lt]
      · subst i; simp [mix, ok.2.1]
  | @outside u a b v b' cs l r p tail ih =>
    cases base with
    | outside q rest =>
      rw [matchCuts] at ok
      refine .outside (reread q ?_) (ih rest ok.2.2)
      intro i lo hi
      rcases Nat.lt_or_eq_of_le hi with lt | eq
      · simp [mix, ok.1 i lo lt]
      · subst i; simp [mix, ok.2.1]

/-- The initial tile agrees by preparation or an entry snapshot.
    The outer proof supplies the unchanged context before and after
    the window (including a final snapshot if this tile is used again)
    and isolation by distance on the designated coordinates. -/
theorem projection (donor : Run M x u a b cs c d)
    (base : Run M y u a f cs g h) (ok : matchCuts x y takeD u cs)
    (accept : Word → Prop) (baseOK : accept y)
    (context : ∀ z, (∀ i, takeD i = false → z i = y i) →
      Run M z u a f cs c h → accept z)
    (isolated : ∀ z, accept z → accept y →
      (∀ i, takeD i = false → z i = y i) → z = y) :
    ∀ i, takeD i = true → x i = y i := by
  have same : ∀ i, takeD i = false → mix takeD x y i = y i := by
    intro i h0
    simp [mix, h0]
  have joined := context _ same (paste donor base ok)
  have eq := isolated _ joined baseOK same
  intro i h1
  simpa [mix, h1] using congrFun eq i

#print axioms reread
#print axioms paste
#print axioms projection

end LookupReplay
