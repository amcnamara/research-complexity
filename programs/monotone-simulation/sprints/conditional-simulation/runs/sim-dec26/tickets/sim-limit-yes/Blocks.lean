import Mathlib.Data.Int.Basic

/-!
Scalar core tests, positive threshold identities and the two orientations.
An integer t is the forward offset even in the reverse phase.
-/
namespace YesBlocks

def Win (z c L : ℤ) := c - 4*L ≤ z ∧ z < c + 5*L
def Mid (z c L : ℤ) := c - 3*L ≤ z ∧ z < c + 2*L
def Box (X Y x y : ℤ) := X ≤ x ∧ Y ≤ y
def Near (X Y x y L : ℤ) := x ≤ X + 10*L ∧ y ≤ Y + 10*L

theorem capture {X Y x y z c L : ℤ} (wt : X+Y = x+y+2*(z-c))
    (w : Win z c L) (box : Box X Y x y) : Near X Y x y L := by
  unfold Win at w
  unfold Box at box
  unfold Near
  omega

theorem ceiling {X Y x y z c L M : ℤ} (wt : X+Y = x+y+2*(z-c))
    (w : Win z c L) (near : Near X Y x y L) (room : x+20*L < M) : X < M := by
  unfold Win at w
  unfold Near at near
  omega

theorem unique {X Y x y x' y' z c L : ℤ} (wt : X+Y = x+y+2*(z-c))
    (w : Win z c L) (sep : x+30*L < x') (a : Near X Y x y L)
    (b : Near X Y x' y' L) : False := by
  unfold Win at w
  unfold Near at a b
  omega

def neutral (z c L t : ℤ) := z < c - 4*L + t
def fwd (z c L t : ℤ) (hit : Prop) :=
  neutral z c L t ∨ (z < c + 4*L + t ∧ hit)
def rev (z c L t : ℤ) (safe : Prop) :=
  c - 4*L + t ≤ z ∧ (z ≤ c - 2*L - t ∨ c + 2*L ≤ z ∨ safe)

/-- The two conditions on complementary orderings use positive counts.
    J is the number of fixed join edges. -/
theorem wires (w w' o o' u v t J z L c : ℤ)
    (h : w = J+z+o) (h' : w' = J+z+o') (hu : w = u+t)
    (hv : w' = v+L-1-t) :
    (neutral z c L t ↔ u-J-c+4*L+1 ≤ o) ∧
    (z < c+4*L+t ↔ u-J-c-4*L+1 ≤ o) ∧
    (c-4*L+t ≤ z ↔ c-4*L+v+L-1 ≤ z+w') ∧
    (z ≤ c-2*L-t ↔ v+L-1-J-c+2*L ≤ o') := by
  unfold neutral
  omega

/-- At the current block, an enabled term from any earlier block in
    this orientation already forces the current term to be true. -/
theorem past (z c L t e : ℤ) (pos : 0 < L) (lo : 0 ≤ t) (gap : L ≤ e)
    (prev now : Prop) :
    (fwd z (c-12*e) L (t+e) prev → fwd z c L t now) ∧
    (rev z (c+12*e) L (t-e) prev → rev z c L t now) := by
  unfold fwd neutral rev
  constructor
  · intro h
    left
    omega
  · intro h
    exact ⟨by omega, Or.inr (Or.inl (by omega))⟩

theorem neutralYes (z c L t : ℤ) (hi : t < L)
    (hit safe : Prop) (unmarked : Mid z c L → safe) :
    (neutral z c L t → fwd z c L t hit) ∧
    (¬neutral z c L t → rev z c L t safe) := by
  unfold Mid at unmarked
  unfold fwd neutral rev
  exact ⟨Or.inl, fun h => ⟨by omega, by
    by_cases m : c-3*L ≤ z ∧ z < c+2*L
    · exact Or.inr (Or.inr (unmarked m))
    · omega⟩⟩

theorem markedYes (z c L t : ℤ) (lo : 0 ≤ t) (hi : t < L)
    (m : Mid z c L) (hit safe bit : Prop) (on : bit → hit) (off : ¬bit → safe) :
    (bit → fwd z c L t hit) ∧ (¬bit → rev z c L t safe) := by
  unfold Mid at m
  unfold fwd rev
  exact ⟨fun h => Or.inr ⟨by omega, on h⟩,
    fun h => ⟨by omega, Or.inr (Or.inr (off h))⟩⟩

theorem exactYes (c L t : ℤ) (lo : 0 ≤ t) (hi : t < L) (bit : Prop) :
    (fwd c c L t bit ↔ bit) ∧ (rev c c L t (¬bit) ↔ ¬bit) := by
  unfold fwd neutral rev
  simp [show ¬c < c-4*L+t by omega, show c < c+4*L+t by omega,
        show c-4*L+t ≤ c by omega, show ¬c ≤ c-2*L-t by omega,
        show ¬c+2*L ≤ c by omega]

theorem neutralNo (z c L t : ℤ) (lo : 0 ≤ t) (hi : t < L)
    (hit safe : Prop) (reject : Win z c L → ¬hit) :
    (fwd z c L t hit → neutral z c L t) ∧
    (rev z c L t safe → ¬neutral z c L t) := by
  unfold Win at reject
  unfold fwd rev neutral
  constructor
  · rintro (h|⟨b,a⟩)
    · exact h
    · by_contra q
      exact reject (by omega) a
  · intro h
    omega

#print axioms capture
#print axioms ceiling
#print axioms unique
#print axioms wires
#print axioms past
#print axioms neutralYes
#print axioms markedYes
#print axioms exactYes
#print axioms neutralNo
end YesBlocks
