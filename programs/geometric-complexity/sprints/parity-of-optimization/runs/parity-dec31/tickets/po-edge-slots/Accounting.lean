import Std

/- The orientation at xy records the slot winning on the x side.
   The two columns act on two physical jumps by the binary path matrix. -/
namespace Accounting

theorem unique_side {X : Type} (win : X → X → Bool)
    (switch : ∀ x y, x ≠ y → win x y = !(win y x))
    (x y : X) (b : Bool)
    (hx : ∀ z, x ≠ z → win x z = b)
    (hy : ∀ z, y ≠ z → win y z = b) : x = y := by
  apply Classical.byContradiction
  intro h
  have e := switch x y h
  rw [hx y h, hy x (Ne.symm h)] at e
  cases b <;> contradiction

abbrev Row := Bool × Bool
def zero : Row := (false, false)
def add (x y : Row) : Row := (x.1 ^^ y.1, x.2 ^^ y.2)
def act (a b t : Row) : Row :=
  add (if t.1 then a else zero) (if t.2 then b else zero)

theorem invertible (a b t u : Row) (ha : a ≠ zero) (hb : b ≠ zero)
    (hd : a ≠ b) (e : act a b t = act a b u) : t = u := by
  rcases a with ⟨a₁, a₂⟩
  rcases b with ⟨b₁, b₂⟩
  rcases t with ⟨t₁, t₂⟩
  rcases u with ⟨u₁, u₂⟩
  revert a₁ a₂ b₁ b₂ t₁ t₂ u₁ u₂
  decide

/-- A sum of unobserved rows has zero image. If its projection
    outside the two test columns is zero, so are those columns. -/
theorem no_hidden_kernel (a b t : Row) (ha : a ≠ zero) (hb : b ≠ zero)
    (hd : a ≠ b) (e : act a b t = zero) : t = zero := by
  exact invertible a b t zero ha hb hd e

#print axioms unique_side
#print axioms invertible
#print axioms no_hidden_kernel
end Accounting
