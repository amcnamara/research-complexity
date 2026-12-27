import Std

/-!
Ternary colors are numbered in the two opposite orders of singleton bits.
A passing pair has distinct colors. The first wire is the comparison bit.
-/
namespace LiftProducts.Winding
abbrev Color := Fin 3
def val (a b : Color) : Bool := decide (a > b)

theorem square : ∀ a b c d : Color,
    a ≠ c → a ≠ d → b ≠ c → b ≠ d →
    (val a c ^^ val a d ^^ val b c ^^ val b d) = false := by decide

/-- The path from global wildcard to global wildcard via a full truth word. -/
def path (x y a b : Color) : Bool := val x b ^^ val a b ^^ val a y

theorem adjacent : ∀ x y a b : Color, x ≠ b → a ≠ b → a ≠ y → x ≠ y →
    path x y a b = val x y := by decide

/-- Once both wildcard colors agree, changing the path parity
must change each of the intermediate colors. -/
theorem switch (x a b c d : Color)
    (h1 : x ≠ b) (h2 : a ≠ b) (h3 : a ≠ x)
    (h4 : x ≠ d) (h5 : c ≠ d) (h6 : c ≠ x)
    (h : path x x a b ≠ path x x c d) : a ≠ c ∧ b ≠ d := by
  have unique : ∀ i j u v : Color, i ≠ j → i ≠ u → j ≠ u → i ≠ v → j ≠ v → u = v :=
    by decide
  constructor
  · rintro rfl
    have e := unique x a b d (Ne.symm h3) h1 h2 h4 h5
    exact h (by rw [e])
  · rintro rfl
    have e := unique b x a c (Ne.symm h1) (Ne.symm h2) (Ne.symm h3)
      (Ne.symm h5) (Ne.symm h6)
    exact h (by rw [e])

theorem forced : ∀ w x a b : Color,
    x ≠ a → x ≠ b → a ≠ b → w ≠ a → w ≠ b → w = x := by decide

theorem tensorFlip (u v p q : Bool) :
    (u ^^ v ^^ p ^^ (u ^^ v ^^ q)) = (p ^^ q) := by
  cases u <;> cases v <;> cases p <;> cases q <;> rfl

#print axioms square
#print axioms adjacent
#print axioms switch
#print axioms forced
#print axioms tensorFlip
end LiftProducts.Winding
