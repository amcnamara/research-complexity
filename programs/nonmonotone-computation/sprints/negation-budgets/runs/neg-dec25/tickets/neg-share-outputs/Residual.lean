import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Group.List.Basic

/-!
A direct list construction for (3). The column class C need only be
closed under pointwise multiplication. Include the zero column. Keep
duplicates and zeros through these equalities. Removing them or merging
only decreases the two costs in the application.
-/
noncomputable section
namespace RawProduct
variable {X : Type*}
variable (C : (X → ℝ) → Prop)
abbrev Term := ℝ × {f : X → ℝ // C f}
abbrev Table := List (Term C)

variable {C}
def eval (x : X) (a : Table C) : ℝ :=
  (a.map fun t => t.1 * t.2.val x).sum

def mass (a : Table C) : ℝ := (a.map fun t => |t.1|).sum

variable (closed : ∀ f g, C f → C g → C (fun x => f x * g x))

def row (s : Term C) (a : Table C) : Table C :=
  a.map fun t => (-(s.1*t.1), ⟨_, closed _ _ s.2.property t.2.property⟩)

def negProd (a b : Table C) : Table C :=
  a.flatMap fun t => row closed t b

def join (a b : Table C) : Table C := a ++ b ++ negProd closed a b

def cover : List (Table C) → Table C
  | [] => []
  | a :: rest => join closed a (cover rest)

@[simp] theorem eval_append (x : X) (a b : Table C) :
    eval x (a ++ b) = eval x a + eval x b := by simp [eval]

@[simp] theorem mass_append (a b : Table C) :
    mass (a ++ b) = mass a + mass b := by simp [mass]

@[simp] theorem eval_cons (x : X) (t : Term C) (a : Table C) :
    eval x (t :: a) = t.1 * t.2.val x + eval x a := by simp [eval]

@[simp] theorem mass_cons (t : Term C) (a : Table C) :
    mass (t :: a) = |t.1| + mass a := by simp [mass]

theorem eval_row (x : X) (t : Term C) (a : Table C) :
    eval x (row closed t a) = -(t.1 * t.2.val x * eval x a) := by
  induction a with
  | nil => simp [row, eval]
  | cons v a ih =>
    rw [show row closed t (v :: a) =
      (-(t.1*v.1), ⟨_, closed _ _ t.2.property v.2.property⟩) :: row closed t a from rfl]
    rw [eval_cons, eval_cons, ih]
    dsimp
    ring

theorem mass_row (t : Term C) (a : Table C) :
    mass (row closed t a) = |t.1| * mass a := by
  induction a with
  | nil => simp [row, mass]
  | cons v a ih =>
    rw [show row closed t (v :: a) =
      (-(t.1*v.1), ⟨_, closed _ _ t.2.property v.2.property⟩) :: row closed t a from rfl]
    rw [mass_cons, mass_cons, ih]
    simp [abs_mul, mul_add]

theorem eval_neg (x : X) (a b : Table C) :
    eval x (negProd closed a b) = -(eval x a * eval x b) := by
  induction a with
  | nil => simp [negProd, eval]
  | cons t a ih =>
    rw [show negProd closed (t :: a) b = row closed t b ++ negProd closed a b from rfl]
    rw [eval_append, eval_row, ih, eval_cons]
    ring

theorem mass_neg (a b : Table C) :
    mass (negProd closed a b) = mass a * mass b := by
  induction a with
  | nil => simp [negProd, mass]
  | cons t a ih =>
    rw [show negProd closed (t :: a) b = row closed t b ++ negProd closed a b from rfl]
    rw [mass_append, mass_row, ih, mass_cons, add_mul]

theorem len_neg (a b : Table C) :
    (negProd closed a b).length = a.length * b.length := by
  induction a with
  | nil => simp [negProd]
  | cons t a ih =>
    rw [show negProd closed (t :: a) b = row closed t b ++ negProd closed a b from rfl]
    rw [List.length_append, ih]
    simp [row, add_mul, add_comm]

theorem residual (x : X) (a b : Table C) :
    1 - eval x (join closed a b) = (1 - eval x a) * (1 - eval x b) := by
  simp only [join, eval_append, eval_neg]
  ring

theorem exact_cover (x : X) (l : List (Table C))
    (hit : ∃ a ∈ l, eval x a = 1) : eval x (cover closed l) = 1 := by
  induction l with
  | nil => simp at hit
  | cons a l ih =>
    rw [cover, ← sub_eq_zero, ← neg_sub, neg_eq_zero, residual]
    obtain ⟨b, h, hb⟩ := hit
    rcases List.mem_cons.mp h with rfl|h
    · simp [hb]
    · simp [ih ⟨b, h, hb⟩]

theorem mass_cover (l : List (Table C)) :
    1 + mass (cover closed l) = (l.map fun a => 1 + mass a).prod := by
  induction l with
  | nil => simp [cover, mass]
  | cons a l ih =>
    rw [cover, join, mass_append, mass_append, mass_neg, List.map_cons,
      List.prod_cons, ← ih]
    ring

theorem len_cover (l : List (Table C)) :
    1 + (cover closed l).length = (l.map fun a => 1 + a.length).prod := by
  induction l with
  | nil => simp [cover]
  | cons a l ih =>
    rw [cover, join, List.length_append, List.length_append, len_neg,
      List.map_cons, List.prod_cons, ← ih]
    ring

#print axioms residual
#print axioms exact_cover
#print axioms mass_cover
#print axioms len_cover
end RawProduct
