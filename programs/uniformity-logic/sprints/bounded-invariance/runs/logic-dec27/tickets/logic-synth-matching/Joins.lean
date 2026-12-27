import Std

/- Ranks in the actual traversal. For a source point x, pos false x is
   its marked start and pos true x the image of its pivot. The layout
   assumes that the bijection with the second starts has been established. -/
namespace MatchingText

structure Layout (X : Type) where
  size : Nat
  width : Bool → Nat
  pos : Bool → X → Nat
  positive : ∀ c, 0 < width c
  full : ∀ c x, pos c x + width c ≤ size
  cover : ∀ i, i < size → ∃ c x, pos c x ≤ i ∧ i < pos c x + width c
  unique : ∀ c x d y i, pos c x ≤ i → i < pos c x + width c →
    pos d y ≤ i → i < pos d y + width d → c = d ∧ x = y
  step : ∀ x i, pos true x ≤ i → i < pos true x + width true →
    i+1 < size → ∃ y, pos true y ≤ i+1 ∧ i+1 < pos true y + width true

variable {X : Type} (L : Layout X)

def second (i : Nat) : Prop :=
  ∃ y, L.pos true y ≤ i ∧ i < L.pos true y + L.width true

theorem suffix {i j : Nat} (start : second L i) (after : i ≤ j)
    (within : j < L.size) : second L j := by
  induction j with
  | zero =>
    have h : i = 0 := by omega
    exact h ▸ start
  | succ j ih =>
    by_cases h : i = j+1
    · exact h ▸ start
    obtain ⟨x, hx, hy⟩ := ih (by omega) (by omega)
    exact L.step x _ hx hy within

theorem before (x y : X) :
    L.pos false x + L.width false ≤ L.pos true y := by
  have f := L.full false x
  have a := L.positive false
  have b := L.positive true
  apply Nat.le_of_not_gt
  intro ho
  have h0 : second L (L.pos true y) := ⟨y, Nat.le_refl _, by omega⟩
  let i := L.pos false x + L.width false - 1
  have h1 : L.pos true y ≤ i := by unfold i; omega
  have h2 : i < L.size := by unfold i; omega
  obtain ⟨z, hz, he⟩ := suffix L h0 h1 h2
  have bad := (L.unique true z false x i hz he
    (by unfold i; omega) (by unfold i; omega)).1
  contradiction

theorem separated {c d : Bool} {x y : X} (lt : L.pos c x < L.pos d y) :
    L.pos c x + L.width c ≤ L.pos d y := by
  apply Nat.le_of_not_gt
  intro h
  have hd := L.positive d
  obtain ⟨rfl, rfl⟩ := L.unique c x d y (L.pos d y) (by omega) h
    (Nat.le_refl _) (by omega)
  omega

/-- Immediately after a full block the next position starts another block
    whenever that position exists. -/
theorem boundary (c : Bool) (x : X)
    (h : L.pos c x + L.width c < L.size) :
    ∃ d y, L.pos d y = L.pos c x + L.width c := by
  have hp := L.positive c
  obtain ⟨d, y, h1, h2⟩ := L.cover _ h
  refine ⟨d, y, Nat.le_antisymm h1 ?_⟩
  by_cases ht : L.pos c x < L.pos d y
  · exact separated L ht
  obtain ⟨rfl, rfl⟩ := L.unique c x d y (L.pos c x)
    (Nat.le_refl _) (by omega) (by omega) (by omega)
  omega

def adjacent (c : Bool) (x y : X) : Prop :=
  L.pos c x < L.pos c y ∧
  ∀ z, L.pos c x < L.pos c z → L.pos c y ≤ L.pos c z

/-- Taking a fixed power of S gives exactly the adjacent relation in
    either induced order. The transported order uses the same X. -/
theorem exactJoin (c : Bool) (x y : X) :
    adjacent L c x y ↔ L.pos c x + L.width c = L.pos c y := by
  have hp := L.positive c
  constructor
  · rintro ⟨lt, next⟩
    have weak := separated L lt
    have fy := L.full c y
    obtain ⟨d, z, he⟩ := boundary L c x (by omega)
    have same : d = c := by
      cases c <;> cases d
      · rfl
      · have h := before L y z
        omega
      · have h := before L z x
        have h0 := L.positive false
        omega
      · rfl
    subst d
    have := next z (by omega)
    omega
  · intro h
    constructor
    · omega
    · intro z hz
      have := separated L hz
      omega

/-- A proposed matching of one letter offset forces its partner to be an
    offset in precisely the pivot block. Assumes the layout offset bounds. -/
theorem samePartner {x y : X} {i j : Nat}
    (hi : i < L.width true) (hj : j < L.width true)
    (h : L.pos true x + i = L.pos true y + j) :
    x = y ∧ i = j := by
  have e := (L.unique true x true y (L.pos true x + i)
    (by omega) (by omega) (by omega) (by omega)).2
  subst y
  exact ⟨rfl, by omega⟩

#print axioms suffix
#print axioms before
#print axioms exactJoin
#print axioms samePartner
end MatchingText
