import Std

/-! Pasting visits of unequal duration. A fixed skeleton specifies the tile,
    window labels, input endpoints and public entry and exit requirements.
    Only the concrete machine's local visit relation is a parameter. -/

namespace TapeReuse

variable {Tile Block Label Symbol Donor : Type}

abbrev Word (Symbol : Type) := Nat → Symbol
abbrev Tape (Tile Block : Type) := Tile → Block

structure Record (Tile Block Label Symbol : Type) where
  count : Nat
  tile : Nat → Tile
  window : Nat → Tile → Label
  cursor : Nat → Nat
  owner : Nat → Label
  consumed : ∀ t, t < count → ∀ i, cursor t ≤ i → i < cursor (t + 1) →
    owner i = window t (tile t)
  localRun : Nat → Word Symbol → Block → Block → Prop
  locality : ∀ t, t < count → ∀ x y a b, localRun t x a b →
    (∀ i, cursor t ≤ i → i ≤ cursor (t + 1) → x i = y i) → localRun t y a b

variable (R : Record Tile Block Label Symbol)

def Follows (x : Word Symbol) (s : Nat → Tape Tile Block) : Prop :=
  ∀ t, t < R.count →
    R.localRun t x (s t (R.tile t)) (s (t + 1) (R.tile t)) ∧
    ∀ r, r ≠ R.tile t → s (t + 1) r = s t r

def mixWord (x : Donor → Word Symbol) (pick : Label → Donor) : Word Symbol :=
  fun i => x (pick (R.owner i)) i

def mixTape (s : Donor → Nat → Tape Tile Block) (pick : Label → Donor) :
    Nat → Tape Tile Block :=
  fun t r => s (pick (R.window t r)) t r

/-- Each label selects one donor across all visits to that tile window.
The input endpoint is included even on a visit that consumes no bit. -/
theorem paste (x : Donor → Word Symbol) (s : Donor → Nat → Tape Tile Block)
    (init : Tape Tile Block)
    (start : ∀ d, s d 0 = init)
    (runs : ∀ d, Follows R (x d) (s d))
    (shared : ∀ t, t < R.count → ∀ d e,
      x d (R.cursor (t + 1)) = x e (R.cursor (t + 1)))
    (snap : ∀ t, t < R.count → ∀ r,
      R.window t r ≠ R.window (t + 1) r → ∀ d e, s d (t + 1) r = s e (t + 1) r)
    (pick : Label → Donor) :
    mixTape R s pick 0 = init ∧ Follows R (mixWord R x pick) (mixTape R s pick) := by
  constructor
  · funext r
    simp only [mixTape, start]
  intro t ht
  have after (r : Tile) : mixTape R s pick (t + 1) r =
      s (pick (R.window t r)) (t + 1) r := by
    unfold mixTape
    by_cases h : R.window t r = R.window (t + 1) r
    · rw [h]
    · exact snap t ht r h _ _
  constructor
  · rw [after]
    apply R.locality t ht _ _ _ _ (runs (pick (R.window t (R.tile t))) t ht).1
    intro i lo hi
    rcases Nat.lt_or_eq_of_le hi with before | atEnd
    · unfold mixWord
      rw [R.consumed t ht i lo before]
    · subst i
      exact shared t ht _ _
  · intro r hr
    rw [after]
    exact (runs (pick (R.window t r)) t ht).2 r hr

/-- An accepting set in which changing the coordinates of one label cannot
move between distinct members forces all donors of this record to agree. -/
theorem unique [DecidableEq Label]
    (x : Donor → Word Symbol) (s : Donor → Nat → Tape Tile Block)
    (init : Tape Tile Block)
    (start : ∀ d, s d 0 = init)
    (runs : ∀ d, Follows R (x d) (s d))
    (shared : ∀ t, t < R.count → ∀ d e,
      x d (R.cursor (t + 1)) = x e (R.cursor (t + 1)))
    (snap : ∀ t, t < R.count → ∀ r,
      R.window t r ≠ R.window (t + 1) r → ∀ d e, s d (t + 1) r = s e (t + 1) r)
    (legal A : Word Symbol → Prop)
    (valid : ∀ d, legal (x d))
    (closed : ∀ pick, legal (mixWord R x pick))
    (sound : ∀ z u, legal z → u 0 = init → Follows R z u → A z)
    (isolated : ∀ z y, A z → A y → ∀ c,
      (∀ i, R.owner i ≠ c → z i = y i) → z = y)
    (d e : Donor) : x d = x e := by
  funext i
  let pick := fun c => if c = R.owner i then e else d
  have run := paste R x s init start runs shared snap pick
  have eq := isolated _ _ (sound _ _ (valid d) (start d) (runs d))
    (sound _ _ (closed pick) run.1 run.2) (R.owner i) (by
      intro j hj
      simp only [mixWord, pick, if_neg hj])
  simpa [mixWord, pick] using congrFun eq i

#print axioms paste
#print axioms unique

end TapeReuse
