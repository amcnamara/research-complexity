import Std

namespace Replace

abbrev Table := Bool → Bool → Bool

def two (g : Table) : Prop :=
  (∃ y, g false y ≠ g true y) ∧ (∃ x, g x false ≠ g x true)

def par (g : Table) : Prop := ∃ b, ∀ x y, g x y = ((x ^^ y) ^^ b)
def canal (g : Table) : Prop :=
  ∃ a b c, ∀ x y, g x y = (((x ^^ a) && (y ^^ b)) ^^ c)

private def tab (a b c d x y : Bool) : Bool :=
  if x then (if y then d else c) else (if y then b else a)

theorem kinds (g : Table) (essential : two g) : par g ∨ canal g := by
  have tables : ∀ a b c d, two (tab a b c d) → par (tab a b c d) ∨ canal (tab a b c d) := by
    unfold two par canal
    decide
  have e : g = tab (g false false) (g false true) (g true false) (g true true) := by
    funext x y
    cases x <;> cases y <;> rfl
  exact e.symm ▸ tables _ _ _ _ (e ▸ essential)

-- One signed side wire per gate. The sign on the running value and
-- the output sign can both be absorbed by the side wire.
def walk : Bool → List Bool → Bool
  | x, [] => x
  | x, a::tail => walk (x ^^ a) tail

theorem phase (x : Bool) (ys : List Bool) :
    walk x ys = (x ^^ walk false ys) := by
  induction ys generalizing x with
  | nil => cases x <;> rfl
  | cons a tail ih =>
    simp only [walk]
    rw [ih (x ^^ a), ih (false ^^ a)]
    cases x <;> cases a <;> cases walk false tail <;> rfl

/-- A first parity join of two copies has no remaining dependence. -/
theorem cancel (x : Bool) (path₁ path₂ : List Bool) :
    (walk x path₁ ^^ walk x path₂) = (walk false path₁ ^^ walk false path₂) := by
  rw [phase x path₁, phase x path₂]
  cases x <;> cases walk false path₁ <;> cases walk false path₂ <;> rfl

/-- With a nonempty chain, start the replacement from its first side
wire. This uses one fewer binary operation. The final sign is free. -/
def substitute (a : Bool) (tail : List Bool) (target : Bool) :=
  walk a tail ^^ target

theorem force (a : Bool) (tail : List Bool) (target : Bool) :
    walk (substitute a tail target) (a::tail) = target := by
  rw [phase]
  simp only [walk, Bool.false_xor, substitute]
  cases walk a tail <;> cases target <;> rfl

/-- No independence between side wires is needed. They are arbitrary
functions of all surviving inputs including the controls. The trial
output can also use the removed input again, via second. -/
theorem reuse {α : Type} (controls : α → Prop) (want : α → Bool)
    (first : α → Bool) (tail : α → List Bool) (target : Bool)
    (second : α → Bool → Bool → Bool)
    (cube : ∀ u, controls u → ∀ x,
      second u x (walk x (first u :: tail u)) = want u) :
    ∀ u, controls u →
      second u (substitute (first u) (tail u) target) target = want u := by
  intro u h
  have eq := cube u h (substitute (first u) (tail u) target)
  rw [force] at eq
  exact eq

/-- The remaining circuit includes every undeleted gate. Charge the
new chain even when the second branch could simplify further. -/
theorem budget (g k residual next : Nat)
    (old : residual + (k+1) + 2 ≤ g)
    (rebuilt : next ≤ residual + k) : next + 3 ≤ g := by omega

#print axioms kinds
#print axioms phase
#print axioms cancel
#print axioms force
#print axioms reuse
#print axioms budget

end Replace
