import Std

/- Binary relation terms and their interpretation in exactly three variable
   names. Quantification replaces a register only within its own subtree. -/
namespace ThreeNames

inductive Name where
  | x | y | z
  deriving DecidableEq

open Name

def spare : Name → Name → Name
  | x, y | y, x => z
  | x, _ | _, x => y
  | _, _ => x

theorem fresh (i j : Name) : spare i j ≠ i ∧ spare i j ≠ j := by
  cases i <;> cases j <;> decide

inductive Term where
  | edge | lt | diag | all
  | rev (p : Term)
  | union (p q : Term)
  | inter (p q : Term)
  | diff (p q : Term)
  | comp (p q : Term)

inductive Formula where
  | edge (i j : Name)
  | lt (i j : Name)
  | eq (i j : Name)
  | neg (p : Formula)
  | conj (p q : Formula)
  | disj (p q : Formula)
  | ex (i : Name) (p : Formula)

def emit : Term → Name → Name → Formula
  | .edge, i, j => .edge i j
  | .lt, i, j => .lt i j
  | .diag, i, j => .eq i j
  | .all, i, _ => .eq i i
  | .rev p, i, j => emit p j i
  | .union p q, i, j => .disj (emit p i j) (emit q i j)
  | .inter p q, i, j => .conj (emit p i j) (emit q i j)
  | .diff p q, i, j => .conj (emit p i j) (.neg (emit q i j))
  | .comp p q, i, j =>
      .ex (spare i j) (.conj (emit p i (spare i j)) (emit q (spare i j) j))

variable {A : Type} (E L : A → A → Prop)

def holds : Term → A → A → Prop
  | .edge, a, b => E a b
  | .lt, a, b => L a b
  | .diag, a, b => a = b
  | .all, _, _ => True
  | .rev p, a, b => holds p b a
  | .union p q, a, b => holds p a b ∨ holds q a b
  | .inter p q, a, b => holds p a b ∧ holds q a b
  | .diff p q, a, b => holds p a b ∧ ¬ holds q a b
  | .comp p q, a, b => ∃ c, holds p a c ∧ holds q c b

def put (ρ : Name → A) (i : Name) (a : A) : Name → A :=
  fun j => if j = i then a else ρ j

def sat : Formula → (Name → A) → Prop
  | .edge i j, ρ => E (ρ i) (ρ j)
  | .lt i j, ρ => L (ρ i) (ρ j)
  | .eq i j, ρ => ρ i = ρ j
  | .neg p, ρ => ¬ sat p ρ
  | .conj p q, ρ => sat p ρ ∧ sat q ρ
  | .disj p q, ρ => sat p ρ ∨ sat q ρ
  | .ex i p, ρ => ∃ a, sat p (put ρ i a)

theorem correct (t : Term) (i j : Name) (ρ : Name → A) :
    sat E L (emit t i j) ρ ↔ holds E L t (ρ i) (ρ j) := by
  induction t generalizing i j ρ with
  | edge | lt | diag | all => simp [emit, sat, holds]
  | rev p ih => simp only [emit, sat, holds, ih]
  | union p q hp hq | inter p q hp hq | diff p q hp hq =>
    simp only [emit, sat, holds, hp, hq]
  | comp p q hp hq =>
    have hi := Ne.symm (fresh i j).1
    have hj := Ne.symm (fresh i j).2
    simp only [emit, sat, holds, hp, hq, put, hi, hj, if_false, if_true]

def somePair (t : Term) : Formula := .ex x (.ex y (emit t x y))

theorem closed (t : Term) (ρ : Name → A) :
    sat E L (somePair t) ρ ↔ ∃ a b, holds E L t a b := by
  simp [somePair, sat, correct, put]

#print axioms correct
#print axioms closed

end ThreeNames
