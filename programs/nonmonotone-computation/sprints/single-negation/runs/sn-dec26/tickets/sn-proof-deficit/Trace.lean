import Mathlib.Order.Monotone.Basic

/- The counts and switch logic of traces.md. Right events below are already
   evaluated on the complement, so they are antitone on the actual word. -/
namespace TraceBound

theorem spare (s j y : ℕ) (cap : y ≤ s)
    (maximal : y = 0 ∨ ∃ i, i + j ≤ s ∧ y = min i s) :
    min j s ≤ s - y := by
  rcases maximal with none | ⟨i, _, _⟩ <;> omega

theorem exactRange (a b h k l s i j v v' y y' : ℕ)
    (shape : l + s = a + h + (b + k) + 1)
    (disjoint : i + j ≤ s)
    (left : min i s ≤ y) (right : min j s ≤ y')
    (low : v + y ≤ a + h) (high : a + h < (l + s) - (v' + y')) :
    v ≤ a - i + h ∧ v' ≤ b - j + k := by omega

variable {W : Type*} [Preorder W]
variable (H L R : W → Prop)

def output (z : W) : Prop := ¬ R z ∨ (L z ∧ ¬ H z)

theorem totality
    (inc : Monotone L) (dec : Antitone R)
    (safe : ∀ z w, z ≤ w → L z → ¬ H z → R w → H w → False) :
    Monotone (output H L R) := by
  intro z w zw hz
  rcases hz with hz | ⟨hz, lo⟩
  · exact Or.inl fun rw => hz (dec zw rw)
  · by_cases hw : H w
    · exact Or.inl fun rw => safe z w zw hz lo rw hw
    · exact Or.inr ⟨inc zw hz, hw⟩

omit [Preorder W] in
theorem image (z : W) (target : Prop)
    (yes : target → L z) (no : ¬ target → R z)
    (leftExact : L z → ¬ H z → target)
    (rightExact : R z → H z → ¬ target) :
    output H L R z ↔ target := by
  constructor
  · rintro (n | ⟨l,h⟩)
    · exact Classical.byContradiction fun nt => n (no nt)
    · exact leftExact l h
  · intro t
    by_cases hw : H z
    · exact Or.inl fun r => rightExact r hw t
    · exact Or.inr ⟨yes t, hw⟩

end TraceBound
#print axioms TraceBound.spare
#print axioms TraceBound.exactRange
#print axioms TraceBound.totality
#print axioms TraceBound.image
