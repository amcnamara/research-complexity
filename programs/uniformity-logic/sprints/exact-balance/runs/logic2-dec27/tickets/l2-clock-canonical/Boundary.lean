import Std

/-! Uniqueness on every finite square. The existence formula is proved by hand. -/
namespace Cut
inductive Color | A | B | C deriving DecidableEq
open Color
inductive Way | h | v | diag | anti | wide | tall deriving DecidableEq

def skip : Way → Color
  | .h | .tall => A
  | .v | .wide => B
  | .diag | .anti => C

def ahead : Way → Bool
  | .h | .v | .diag => true
  | _ => false

def other : Color → Color → Color
  | A, B | B, A => C
  | A, C | C, A => B
  | _, _ => A

structure Cell where
  shade : Color
  out : Way → Option Color

def link (u : Color) (d : Way) (src dst : Option Color) : Prop :=
  if u = skip d then dst = src
  else if ahead d then src = some u ∧ dst = some (other (skip d) u)
  else src ≠ some u ∧ dst = some u

def test (input : Way → Option Color) (c : Cell) : Prop :=
  ∀ d, link c.shade d (input d) (c.out d)

def witness (u v : Color) : Way :=
  match other u v with
  | A => .h | B => .v | C => .diag

theorem both (u v : Color) (ne : u ≠ v) :
    ahead (witness u v) ∧ u ≠ skip (witness u v) ∧ v ≠ skip (witness u v) := by
  cases u <;> cases v <;> first | contradiction | decide

theorem uniqueCell (src : Way → Option Color) (c e : Cell)
    (h : test src c) (g : test src e) : c = e := by
  obtain ⟨u, s⟩ := c
  obtain ⟨v, t⟩ := e
  have same : u = v := by
    apply Classical.byContradiction
    intro ne
    obtain ⟨first, a, b⟩ := both u v ne
    have hs := h (witness u v)
    have gt := g (witness u v)
    simp only [link, if_neg a, if_neg b, if_pos first] at hs gt
    exact ne (Option.some.inj (hs.1.symm.trans gt.1))
  subst v
  have st : s = t := by
    funext d
    have hs := h d
    have gt := g d
    by_cases ignored : u = skip d
    · simp only [link, if_pos ignored] at hs gt
      exact hs.trans gt.symm
    · by_cases hd : ahead d
      · simp only [link, if_neg ignored, if_pos hd] at hs gt
        exact hs.2.trans gt.2.symm
      · simp only [link, if_neg ignored, if_neg hd] at hs gt
        exact hs.2.trans gt.2.symm
  rw [st]

abbrev Site (w : Nat) := Fin w × Fin w
variable {w : Nat}

def dx : Way → Int
  | .v => 0 | .wide => 2 | _ => 1
def dy : Way → Int
  | .h => 0 | .anti => -1 | .tall => 2 | _ => 1

def prev (p : Site w) (d : Way) : Option (Site w) :=
  let a := (p.1.val : Int) - dx d
  let b := (p.2.val : Int) - dy d
  if t : 0 ≤ a ∧ a < w ∧ 0 ≤ b ∧ b < w then
    some (⟨a.toNat, by omega⟩, ⟨b.toNat, by omega⟩)
  else none

theorem earlier (p q : Site w) (d : Way) (h : prev p d = some q) :
    q.1.val < p.1.val ∨ (q.1.val = p.1.val ∧ q.2.val < p.2.val) := by
  unfold prev at h
  dsimp only at h
  split at h
  · have eq := Option.some.inj h
    subst q
    have move : (dx d = 0 ∧ dy d = 1) ∨ 0 < dx d := by cases d <;> decide
    dsimp only
    omega
  · contradiction

def seed (p : Site w) : Way → Option Color
  | .h | .v => some C
  | .diag => if p.2.val = 0 then some B else some A
  | _ => none

def input (F : Site w → Cell) (p : Site w) (d : Way) : Option Color :=
  match prev p d with
  | none => seed p d
  | some q => (F q).out d

def legal (F : Site w → Cell) := ∀ p, test (input F p) (F p)

theorem uniqueAt {F G : Site w → Cell} (a : legal F) (b : legal G)
    (p : Site w) : F p = G p := by
  have eq : input F p = input G p := by
    funext d
    unfold input
    cases e : prev p d with
    | none => rfl
    | some q =>
      have step := earlier p q d e
      have ih := uniqueAt a b q
      exact congrArg (fun c : Cell => c.out d) ih
  apply uniqueCell (input F p) _ _ (a p)
  rw [eq]
  exact b p
termination_by (p.1.val, p.2.val)
decreasing_by
  rcases step with lt | ⟨eq, lt⟩
  · exact Prod.Lex.left _ _ lt
  · rw [eq]
    exact Prod.Lex.right _ lt

theorem uniqueSquare {F G : Site w → Cell} (a : legal F) (b : legal G) :
    F = G := funext (uniqueAt a b)

#print axioms uniqueCell
#print axioms uniqueSquare
end Cut
