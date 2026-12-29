import Std

/- A site is either a perimeter incidence P or a triangle X. Distinct
   sides of a shared edge give different members of P. A requested
   direction of true means successor, false means predecessor.
   Only well-formed tags are used. Extra binary codes loop separately. -/
namespace Copies

inductive Tag (P : Type) where
  | one (p : P)
  | two (p q : P)

inductive Node (P X : Type) where
  | start
  | atSite (t : Tag P) (x : Sum P X)

open Tag Node Sum

structure Flow (P X : Type) where
  key : P → Nat
  uniqueKey : ∀ p q, key p = key q → p = q
  box : Sum P X → Nat
  cap : ∀ p a b, box (inl a) = box (inl p) → box (inl b) = box (inl p) →
    a ≠ b → p = a ∨ p = b
  core : Bool → Sum P X → Option (Sum P X)
  inverse : ∀ d x y, core d x = some y → core (!d) y = some x
  localEdge : ∀ d x y, core d x = some y → box y = box x
  missing : P → Bool
  port : ∀ p d, core d (inl p) = none ↔ d = missing p
  inlet : P
  entry : missing inlet = false
  across : P → Option P
  exterior : ∀ p, across p = none ↔ p = inlet
  shared : ∀ p q, across p = some q →
    across q = some p ∧ missing q = !missing p

variable {P X : Type}

/-- Pairs run backwards. -/
def orient (t : Tag P) (d : Bool) : Bool :=
  match t with
  | one _ => d
  | two _ _ => !d

theorem opposite (t : Tag P) (d : Bool) : orient t (!d) = !orient t d := by
  cases t <;> rfl

theorem twice (t : Tag P) (d : Bool) : orient t (orient t d) = d := by
  cases t <;> simp [orient]

namespace Flow
variable (s : Flow P X)

def valid (t : Tag P) (i : Nat) : Prop :=
  match t with
  | one p => s.box (inl p) = i
  | two p q => s.box (inl p) = i ∧ s.box (inl q) = i ∧ s.key p < s.key q

def legal : Node P X → Prop
  | start => True
  | atSite t x => s.valid t (s.box x)

def pair (p q : P) : Tag P :=
  if s.key p < s.key q then two p q else two q p

def cross (p : P) : Node P X :=
  match s.across p with
  | none => start
  | some q => atSite (one q) (inl q)

variable [DecidableEq P]

/-- The only external join at p is the singleton p. All other tags
    toggle membership of p. No enumeration of the box is available. -/
def join (p : P) : Tag P → Node P X
  | one q => if p = q then s.cross p else atSite (s.pair p q) (inl p)
  | two a b => atSite (one (if p = a then b else a)) (inl p)

def step (d : Bool) : Node P X → Option (Node P X)
  | start => if d then some (atSite (one s.inlet) (inl s.inlet)) else none
  | atSite t x =>
    match s.core (orient t d) x with
    | some y => some (atSite t y)
    | none => match x with
      | inl p => some (s.join p t)
      | inr _ => none

theorem fill {p : P} {t : Tag P} {d : Bool}
    (h : orient t d = s.missing p) :
    s.step d (atSite t (inl p)) = some (s.join p t) := by
  simp [step, (s.port p _).mpr h]

theorem source :
    s.step false start = none ∧
    s.step true start = some (atSite (one s.inlet) (inl s.inlet)) ∧
    s.step false (atSite (one s.inlet) (inl s.inlet)) = some start := by
  refine ⟨rfl, rfl, ?_⟩
  rw [s.fill (by simpa [orient] using s.entry.symm)]
  simp [join, cross, (s.exterior _).mpr rfl]

theorem ordered {p q : P} (ne : p ≠ q) (eq : s.box (inl q) = s.box (inl p)) :
    s.valid (s.pair p q) (s.box (inl p)) ∧
    s.join p (s.pair p q) = atSite (one q) (inl p) := by
  have diff : s.key p ≠ s.key q := fun h => ne (s.uniqueKey _ _ h)
  by_cases lt : s.key p < s.key q
  · simp [pair, lt, valid, eq, join]
  · have gt : s.key q < s.key p := by omega
    simp [pair, lt, valid, eq, gt, join, ne]

/-- The join made by a port always goes to a legal word whose opposite
    request uses the inverse join, including at the sole exterior port. -/
theorem joinBack (p : P) (t : Tag P) (d : Bool)
    (ok : s.valid t (s.box (inl p))) (h : orient t d = s.missing p) :
    s.legal (s.join p t) ∧ s.step (!d) (s.join p t) = some (atSite t (inl p)) := by
  cases t with
  | one q =>
    change d = s.missing p at h
    by_cases e : p = q
    · subst q
      simp only [join, if_true]
      cases link : s.across p with
      | none =>
        have eq := (s.exterior p).mp link
        subst p
        simp [cross, link, legal, step, h, s.entry]
      | some r =>
        obtain ⟨back, opp⟩ := s.shared _ _ link
        simp only [cross, link]
        refine ⟨rfl, ?_⟩
        rw [s.fill (by simp [orient, h, opp])]
        simp [join, cross, back]
    · obtain ⟨good, back⟩ := s.ordered e ok
      simp only [join, if_neg e]
      refine ⟨good, ?_⟩
      have flip : orient (s.pair p q) (!d) = s.missing p := by
        unfold pair
        split <;> simp [orient, h]
      rw [s.fill flip, back]
  | two a b =>
    obtain ⟨ha, hb, lt⟩ := ok
    have ne : a ≠ b := by
      intro eq
      subst b
      omega
    have hd : (!d) = s.missing p := h
    rcases s.cap p a b ha hb ne with e | e
    · subst p
      simp only [join, if_true]
      refine ⟨hb, ?_⟩
      rw [s.fill (by exact hd)]
      simp [join, ne, pair, lt]
    · subst p
      have gt : ¬ s.key b < s.key a := by omega
      simp only [join, if_neg ne.symm]
      refine ⟨ha, ?_⟩
      rw [s.fill (by exact hd)]
      simp [join, ne.symm, pair, gt]

theorem reciprocal (d : Bool) (u v : Node P X)
    (ok : s.legal u) (edge : s.step d u = some v) :
    s.legal v ∧ s.step (!d) v = some u := by
  cases u with
  | start =>
    cases d with
    | false => contradiction
    | true =>
      simp only [step, if_true, Option.some.injEq] at edge
      subst v
      exact ⟨rfl, s.source.2.2⟩
  | atSite t x =>
    cases e : s.core (orient t d) x with
    | some y =>
      simp only [step, e, Option.some.injEq] at edge
      subst v
      constructor
      · simp only [legal, s.localEdge _ _ _ e]
        exact ok
      · simp [step, opposite, s.inverse _ _ _ e]
    | none =>
      cases x with
      | inr x => simp [step, e] at edge
      | inl p =>
        simp only [step, e, Option.some.injEq] at edge
        subst v
        exact s.joinBack p t d ok ((s.port p _).mp e)

def endpoint {A : Type} (f : Bool → A → Option A) (x : A) : Prop :=
  ∃ d, f d x = none ∧ f (!d) x ≠ none

theorem internal (p : P) (t : Tag P) :
    ¬ endpoint s.step (atSite t (inl p)) := by
  rintro ⟨d, h, _⟩
  cases e : s.core (orient t d) (inl p) <;> simp [step, e] at h

theorem faces (x : X) (t : Tag P) :
    endpoint s.step (atSite t (inr x)) ↔ endpoint s.core (inr x) := by
  have hole (d : Bool) : s.step d (atSite t (inr x)) = none ↔
      s.core (orient t d) (inr x) = none := by
    cases e : s.core (orient t d) (inr x) <;> simp [step, e]
  constructor
  · rintro ⟨d, h, live⟩
    refine ⟨orient t d, (hole _).mp h, ?_⟩
    rw [← opposite]
    exact fun e => live ((hole _).mpr e)
  · rintro ⟨d, h, live⟩
    refine ⟨orient t d, (hole _).mpr (by simpa only [twice] using h), ?_⟩
    intro e
    have := (hole _).mp e
    rw [opposite, twice] at this
    exact live this

end Flow

/-- A named port of a charged box under the cap gives the vote,
    irrespective of the endpoint's own sign or the copy orientation.
    'aligned' says nonzero box and half counts have matching signs. -/
theorem vote (i o : Nat) (d : Int) (right outgoing : Bool)
    (named : if outgoing then 0 < o else 0 < i)
    (cap : i + o ≤ 2) (occupied : (i : Int) - o ≠ 0)
    (aligned : let h := if right then d else 1-d
               (0 < (i : Int) - o → 0 < h) ∧ ((i : Int) - o < 0 → h < 0)) :
    (right != outgoing) = decide (0 < d) := by
  cases right <;> cases outgoing <;> simp at * <;> omega

end Copies

#print axioms Copies.Flow.source
#print axioms Copies.Flow.reciprocal
#print axioms Copies.Flow.internal
#print axioms Copies.Flow.faces
#print axioms Copies.vote
