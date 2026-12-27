import Std

/- Only the oracle interface. A segment may contain any number of
   append, silent and submit events, or be empty. -/
namespace Width

abbrev Word := List Bool
abbrev Oracle := Word → Bool

structure Programs where
  initial : Nat → Bool → Nat → Prop
  edge : Nat → Bool → Nat → Nat → Bool → Nat → Prop
  final : Nat → Bool → Nat → Prop

inductive Read (P : Programs) (m : Nat) (r : Bool) : Nat → Nat → Word → Prop where
  | start {v} : P.initial m r v → Read P m r 0 v []
  | step {i v w b v'} : Read P m r i v w → P.edge m r i v b v' →
      Read P m r (i+1) v' (w ++ [b])

theorem Read.length {P m r i v w} (h : Read P m r i v w) : w.length = i := by
  induction h with
  | start => rfl
  | step _ _ ih => simp [ih]

def Sound (P : Programs) (O : Oracle) : Prop :=
  ∀ m r v w, w.length = m → Read P m r m v w → P.final m r v → O w = r

inductive Tag where
  | empty
  | live (m : Nat) (r : Bool) (i v : Nat)
  | tail

inductive Event where
  | emit (b : Bool)
  | call (r : Bool)
  | wait

inductive Certified (P : Programs) (O : Oracle) : Tag → Event → Tag → Prop where
  | beginWord {m r v b v'} : 0 < m → P.initial m r v → P.edge m r 0 v b v' →
      Certified P O .empty (.emit b) (.live m r 1 v')
  | more {m r i v b v'} : i < m → P.edge m r i v b v' →
      Certified P O (.live m r i v) (.emit b) (.live m r (i+1) v')
  | answer {m r v} : P.final m r v → Certified P O (.live m r m v) (.call r) .empty
  | immediate : Certified P O .empty (.call (O [])) .empty
  | abandon {b} : Certified P O .empty (.emit b) .tail
  | extendTail {b} : Certified P O .tail (.emit b) .tail
  | stay {s} : Certified P O s .wait s

inductive Actual (O : Oracle) : Word → Event → Word → Prop where
  | append {w b} : Actual O w (.emit b) (w ++ [b])
  | reply {w} : Actual O w (.call (O w)) []
  | stay {w} : Actual O w .wait w

def Agrees (P : Programs) (w : Word) : Tag → Prop
  | .empty => w = []
  | .live m r i v => Read P m r i v w
  | .tail => True

theorem one {P O s e t w} (ok : Sound P O) (tag : Agrees P w s)
    (h : Certified P O s e t) : ∃ w', Actual O w e w' ∧ Agrees P w' t := by
  cases h with
  | beginWord _ init edge =>
      change w = [] at tag
      subst w
      exact ⟨_, .append, Read.step (.start init) edge⟩
  | more _ edge => exact ⟨_, .append, Read.step tag edge⟩
  | answer final =>
      have hw := ok _ _ _ w (Read.length tag) tag final
      exact ⟨[], hw ▸ Actual.reply, rfl⟩
  | immediate =>
      change w = [] at tag
      subst w
      exact ⟨[], .reply, rfl⟩
  | abandon => exact ⟨_, .append, trivial⟩
  | extendTail => exact ⟨_, .append, trivial⟩
  | stay => exact ⟨_, .stay, tag⟩

inductive Walk {α : Type} (R : α → Event → α → Prop) : α → List Event → α → Prop where
  | nil {s} : Walk R s [] s
  | cons {s e t es u} : R s e t → Walk R t es u → Walk R s (e :: es) u

theorem Walk.join {α : Type} {R : α → Event → α → Prop} {a b c xs ys}
    (x : Walk R a xs b) (y : Walk R b ys c) : Walk R a (xs ++ ys) c := by
  induction x with
  | nil => exact y
  | cons step _ ih => exact .cons step (ih y)

theorem realize {P O s es t w} (ok : Sound P O) (tag : Agrees P w s)
    (h : Walk (Certified P O) s es t) :
    ∃ w', Walk (Actual O) w es w' ∧ Agrees P w' t := by
  induction h generalizing w with
  | nil => exact ⟨_, .nil, tag⟩
  | cons step _ ih =>
      obtain ⟨_, real, mid⟩ := one ok tag step
      obtain ⟨_, rest, last⟩ := ih mid
      exact ⟨_, .cons real rest, last⟩

/-- Each trace can have a different donor. Only the adjoining tags match. -/
inductive Visits (P : Programs) (O : Oracle) : Tag → List (List Event) → Tag → Prop where
  | done {s} : Visits P O s [] s
  | next {s es t rest u} : Walk (Certified P O) s es t → Visits P O t rest u →
      Visits P O s (es :: rest) u

theorem Visits.join {P O s parts t} (h : Visits P O s parts t) :
    Walk (Certified P O) s parts.flatten t := by
  induction h with
  | done => exact .nil
  | next part _ ih => exact part.join ih

/-- In particular there is no condition on the final tag or final buffer. -/
theorem simultaneous {P O parts t} (ok : Sound P O) (h : Visits P O .empty parts t) :
    ∃ w, Walk (Actual O) [] parts.flatten w ∧ Agrees P w t :=
  realize (s := .empty) ok rfl h.join

#print axioms Read.length
#print axioms one
#print axioms simultaneous

end Width
