import Std

/- Pinning one point in each of two matched orders. Atoms are interpreted
   predicates at two arguments. Bits are occurrence-indexed, even if two
   subtrees have identical syntax. Bound names may be reused or unused. -/
namespace Columns

variable {X Y : Type}

def after (lt : X → X → Prop) (pin : X → Prop) (z : X) :=
  ∃ w, pin w ∧ lt w z

theorem nextPoint (lt : X → X → Prop) (pin : X → Prop) (a z : X)
    (hp : ∀ w, pin w ↔ w = a) :
    (after lt pin z ∧ ¬∃ w, after lt pin w ∧ lt w z) ↔
    (lt a z ∧ ¬∃ w, lt a w ∧ lt w z) := by
  simp only [after, hp, exists_eq_left]

theorem allPins (M : X → Y → Prop) (lt : Y → Y → Prop)
    (onto : ∀ y, ∃ x, M x y) (single : ∀ x y z, M x y → M x z → y = z) :
    (∀ a y z, after lt (M a) y → lt y z → after lt (M a) z) ↔
    (∀ b y z, lt b y → lt y z → lt b z) := by
  constructor
  · intro h b y z by' yz
    obtain ⟨a, ab⟩ := onto b
    obtain ⟨w, aw, wz⟩ := h a y z ⟨b, ab, by'⟩ yz
    rwa [single a b w ab aw]
  · rintro h a y z ⟨w, aw, wy⟩ yz
    exact ⟨w, aw, h w y z wy yz⟩

theorem witnesses (M : X → Y → Prop) (total : ∀ x, ∃ r, M x r) (P : X → Prop) :
    (∃ x r, M x r ∧ P x) ↔ ∃ x, P x := by
  constructor
  · rintro ⟨x, _, _, e⟩
    exact ⟨x, e⟩
  · rintro ⟨x, e⟩
    obtain ⟨r, h⟩ := total x
    exact ⟨x, r, h, e⟩

inductive Test (X : Type) where
  | atom (p : X → X → Prop)
  | neg (p : Test X)
  | both (p q : Test X)
  | bindX (p : Test X)
  | bindY (p : Test X)

namespace Test

def eval : Test X → X → X → Prop
  | .atom a, x, y => a x y
  | .neg p, x, y => ¬p.eval x y
  | .both p q, x, y => p.eval x y ∧ q.eval x y
  | .bindX p, _, y => ∃ x, p.eval x y
  | .bindY p, x, _ => ∃ y, p.eval x y

def Bits : Test X → Type
  | .atom _ => Unit
  | .neg p => p.Bits
  | .both p q => p.Bits × q.Bits
  | .bindX p => (X → Prop) × p.Bits
  | .bindY p => (X → Prop) × p.Bits

def correct : (p : Test X) → p.Bits
  | .atom _ => ()
  | .neg p => p.correct
  | .both p q => (p.correct, q.correct)
  | .bindX p => (fun y => ∃ x, p.eval x y, p.correct)
  | .bindY p => (fun x => ∃ y, p.eval x y, p.correct)

-- Stop at the first quantifier and use its column.
def read : (p : Test X) → p.Bits → X → X → Prop
  | .atom a, _, x, y => a x y
  | .neg p, b, x, y => ¬p.read b x y
  | .both p q, b, x, y => p.read b.1 x y ∧ q.read b.2 x y
  | .bindX _, b, _, y => b.1 y
  | .bindY _, b, x, _ => b.1 x

-- The pin is y when x is bound and x when y is bound.
def check (M : X → Y → Prop) : (p : Test X) → p.Bits → Prop
  | .atom _, _ => True
  | .neg p, b => p.check M b
  | .both p q, b => p.check M b.1 ∧ q.check M b.2
  | .bindX p, b => p.check M b.2 ∧
      ∀ y, b.1 y ↔ ∃ x r, M x r ∧ p.read b.2 x y
  | .bindY p, b => p.check M b.2 ∧
      ∀ x, b.1 x ↔ ∃ y r, M y r ∧ p.read b.2 x y

theorem lookup (p : Test X) (x y : X) : p.read p.correct x y ↔ p.eval x y := by
  induction p <;> simp_all [read, correct, eval]

theorem unique (M : X → Y → Prop) (total : ∀ x, ∃ r, M x r)
    (p : Test X) (b : p.Bits) : p.check M b ↔ b = p.correct := by
  induction p with
  | atom a => cases b; exact iff_of_true trivial rfl
  | neg p ih => exact ih b
  | both p q hp hq =>
    obtain ⟨c, d⟩ := b
    change p.check M c ∧ q.check M d ↔ (c, d) = (p.correct, q.correct)
    rw [hp, hq, Prod.mk.injEq]
  | bindX p ih =>
    obtain ⟨c, d⟩ := b
    change p.check M d ∧ (∀ y, c y ↔ ∃ x r, M x r ∧ p.read d x y) ↔
      (c, d) = ((fun y => ∃ x, p.eval x y), p.correct)
    rw [ih, and_comm, Prod.mk.injEq]
    apply and_congr_left
    rintro rfl
    simp only [witnesses M total, lookup, funext_iff, eq_iff_iff]
  | bindY p ih =>
    obtain ⟨c, d⟩ := b
    change p.check M d ∧ (∀ x, c x ↔ ∃ y r, M y r ∧ p.read d x y) ↔
      (c, d) = ((fun x => ∃ y, p.eval x y), p.correct)
    rw [ih, and_comm, Prod.mk.injEq]
    apply and_congr_left
    rintro rfl
    simp only [witnesses M total, lookup, funext_iff, eq_iff_iff]

#print axioms nextPoint
#print axioms allPins
#print axioms witnesses
#print axioms lookup
#print axioms unique

end Test
end Columns
