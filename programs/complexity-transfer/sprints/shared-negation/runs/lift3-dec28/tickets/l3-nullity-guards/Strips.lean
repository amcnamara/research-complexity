import Mathlib.Tactic

namespace NullityStrips

/-- A proposed positive cell is tested against a negative above both guards.
    The rank coordinate of the marked matrix increases by the extra one. -/
theorem crossing (g p q dx rx dy ry : ℕ)
    (budget : g ≤ p + (q - 1)) (positive : dx ≤ dy) (rank : rx ≤ ry)
    (range : dy + ry < dx + rx + g) :
    (dx ≤ dy ∧ dy < dx+p) ∨ (rx ≤ ry + 1 ∧ ry + 1 < rx+q) := by
  omega

theorem gap (g p q : ℕ) (budget : p + (q - 1) < g) :
    ∃ i j : ℕ, i + j < g ∧ p ≤ i ∧ q ≤ j+1 := by
  exact ⟨p,q-1,budget,le_rfl,by omega⟩

/-- A nonempty interval with limited width cannot touch both ends.
    Choose a single constant above every lower truncated query value
    and below every upper one. -/
theorem substitute (lo hi p x y : ℕ)
    (width : hi < lo + p) (sep : x+p ≤ y) :
    (x < lo ∨ hi < y) := by
  omega

/-- Padding a narrower instance. Rank and nullity can vary independently
    over the enclosing rectangle. The two sides can use unrelated masks. -/
theorem padded (m n g w i j dx rx dy ry : ℕ)
    (space : n + g ≤ m) (room : i+j+14*w ≤ g)
    (xlo : w ≤ dx) (xhi : dx ≤ 7*w) (xwt : n ≤ dx+rx)
    (xend : dx+rx < n+w)
    (ylo : w ≤ dy) (yhi : dy ≤ 7*w) (ywt : n ≤ dy+ry)
    (yend : dy+ry < n+w) :
    let a := g-w
    let k := m-n-a
    let z := i+6*w
    let b := j+7*w
    m ≤ k+a+rx+dx ∧ k+a+rx+dx < m+g ∧
    m ≤ k+a+ry+dy+z+b ∧ k+a+ry+dy+z+b < m+g ∧
    g ≤ a+dx ∧ a+dx ≤ 7*g ∧ g ≤ a+dy+z ∧ a+dy+z ≤ 7*g ∧
    a+dx+i ≤ a+dy+z ∧ k+rx+j ≤ k+ry+b ∧
    k+n+2*w+b ≤ m+2*g := by
  dsimp
  omega

/-- Monotone substitution for a residual combiner on raw bits and side data. -/
theorem freeze {X A : Type} [Preorder A]
    (f : X → Prop) (C : X → A → Prop) (info : X → A) (c : A)
    (mono : ∀ x a b, a ≤ b → C x a → C x b)
    (correct : ∀ x, C x (info x) ↔ f x)
    (yes : ∀ x, f x → info x ≤ c)
    (no : ∀ x, ¬ f x → c ≤ info x) :
    ∀ x, C x c ↔ f x := by
  intro x
  constructor
  · intro h
    by_contra h'
    exact h' ((correct x).mp (mono x _ _ (no x h') h))
  · intro h
    exact mono x _ _ (yes x h) ((correct x).mpr h)

#print axioms crossing
#print axioms gap
#print axioms substitute
#print axioms padded
#print axioms freeze
end NullityStrips
