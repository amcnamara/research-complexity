import Std

/- Logical parts of the exterior argument. No graph lower bound is assumed here. -/
namespace Exterior

theorem opposed {X Y : Type} (low : X → Prop) (high : Y → Prop)
    (lx : X → X → Prop) (ly : Y → Y → Prop)
    (a : X) (b : Y) (la : low a) (hb : high b)
    (low_bound : ∀ x, low x → lx a x → x = a)
    (high_bound : ∀ y, high y → ly y b → y = b)
    (downward : ∀ x, low a → lx x a → low x)
    (upward : ∀ y, high b → ly b y → high y)
    (x : X) (y : Y)
    (pins : (∃ u v, low u ∧ high v ∧ u ≠ a ∧ v ≠ b ∧
                  (∀ t, lx t x → lx t u) ∧ (∀ t, ly y t → ly v t)) ∨
              (¬low x ∧ ¬high y)) :
    ¬(lx a x ∧ ly b y) ∧ ¬(lx x a ∧ ly y b) := by
  rcases pins with ⟨u,v,lu,hv,ne,ne',hx,hy⟩ | ⟨nx,ny⟩
  · exact ⟨fun h => ne (low_bound u lu (hx a h.1)),
           fun h => ne' (high_bound v hv (hy b h.2))⟩
  · exact ⟨fun h => ny (upward y hb h.2), fun h => nx (downward x la h.1)⟩

theorem forward {X : Type} (f : X → Prop) (H : X → Nat → Prop)
    (P A : Nat) (inc : ∀ x i j, P ≤ i → i ≤ j → j ≤ A → H x i → H x j)
    (yes : ∀ x, f x → H x P) (no : ∀ x, ¬f x → ¬H x A)
    (x : X) (i : Nat) (l : P ≤ i) (h : i ≤ A) : H x i ↔ f x := by
  constructor
  · intro v
    exact Classical.byContradiction fun z => no x z (inc x i A l h (Nat.le_refl _) v)
  · exact fun v => inc x P i (Nat.le_refl _) l h (yes x v)

theorem eitherCover {X I J : Type} (f : X → Prop)
    (H : X → I → Prop) (L : X → J → Prop)
    (yes : ∀ x, f x → ∀ i, H x i) (no : ∀ x, ¬f x → ∀ j, ¬L x j)
    (decodes : ∀ x y, H x = H y → L x = L y → f x → f y) :
    (∀ x, ¬f x → ∃ i, ¬H x i) ∨ (∀ x, f x → ∃ j, L x j) := by
  by_cases h : ∀ x, ¬f x → ∃ i, ¬H x i
  · exact Or.inl h
  right
  intro y fy
  apply Classical.byContradiction
  intro c
  apply h
  intro x nx
  apply Classical.byContradiction
  intro b
  apply nx
  apply decodes y x
  · funext i
    exact propext ⟨fun _ => Classical.byContradiction fun z => b ⟨i,z⟩,fun _ => yes y fy i⟩
  · funext j
    exact propext ⟨fun v => False.elim (c ⟨j,v⟩),fun v => False.elim (no x nx j v)⟩
  · exact fy

theorem middle (P U j : Nat) (hj : P ≤ j) (hk : j ≤ U)
    (h : j = (P+U)/2) : U-P+1 ≤ 2*(j-P+1) ∧ U-P+1 ≤ 2*(U-j+1) := by
  omega

theorem pad (n Q d active c g P U j : Nat) (h : active+d = n)
    (l : 3*P ≥ n) (r : 3*U ≤ 2*n) (b : 16*active ≤ 3*n)
    (ca : c+Q ≤ active) (kg : g ≤ Q) (lo : P ≤ j) (hi : j ≤ U) :
    c+g+(j-c-g) = j ∧ (j-c-g) ≤ d ∧ (P-c-g) ≤ (j-c-g) ∧
      (j-c-g) ≤ U-c-g := by omega

theorem flags (a m u g q : Nat) (gm : g ≤ m) (lo : a+m ≤ q) (hi : q ≤ a+m+u) :
    m-g ≤ m ∧ q-a-m ≤ u ∧ a+g+(m-g)+(q-a-m) = q := by omega

#print axioms opposed
#print axioms forward
#print axioms eitherCover
#print axioms middle
#print axioms pad
#print axioms flags

end Exterior
