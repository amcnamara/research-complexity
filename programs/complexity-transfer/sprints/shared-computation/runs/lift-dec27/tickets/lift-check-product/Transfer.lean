import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Independent algebraic check. Every surviving host wire has exactly one
   public role. No function supplied to Bob can depend on the addresses. -/
namespace ProductCheck
abbrev Bit := ZMod 2
def bit (b : Bool) : Bit := if b then 1 else 0

inductive Slot (E J : Type) where
  | fixed (b : Bool)
  | pivot
  | data (edge : E) (address : J)

variable {W E J : Type}

def left [DecidableEq J] (role : W → Slot E J)
    (mark : (E → J) → W → Bool) (x : E → J) (w : W) : Bool :=
  match role w with
  | .fixed b => b
  | .pivot => mark x w
  | .data e j => if j = x e then mark x w else false

def right (role : W → Slot E J) (y : E → J → Bool) (w : W) : Bool :=
  match role w with
  | .fixed b => b
  | .pivot => true
  | .data e j => y e j

def base (role : W → Slot E J) (w : W) : Bit :=
  match role w with
  | .fixed b => bit b
  | _ => 0

def move (role : W → Slot E J) (mark : W → Bool) (w : W) : Bit :=
  match role w with
  | .pivot => bit (mark w)
  | _ => 0

def path [DecidableEq E] [DecidableEq J] (role : W → Slot E J)
    (mark : W → Bool) (x : E → J) (f : E) (w : W) : Bit :=
  match role w with
  | .data e j => if f = e ∧ j = x e then bit (mark w) else 0
  | _ => 0

variable [Fintype E] [DecidableEq E] [DecidableEq J]

theorem wires (role : W → Slot E J) (mark : (E → J) → W → Bool)
    (x : E → J) (y : E → J → Bool) :
    (fun w => bit (left role mark x w && right role y w)) =
      base role + move role (mark x) + ∑ f, bit (y f (x f)) • path role (mark x) x f := by
  funext w
  simp only [Pi.add_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
  cases h : role w with
  | fixed b => cases b <;> simp [left, right, base, move, path, h]
  | pivot => simp [left, right, base, move, path, h]
  | data e j =>
    by_cases eq : j = x e
    · subst j
      simp [left, right, base, move, path, h, mul_ite]
      cases mark x w <;> cases y e (x e) <;> simp [bit]
    · simp [left, right, base, move, path, h, eq, bit]

/-- At a host vertex, bd sums incident wires. z indicates the initial hit,
    live indicates a selected tuple center, c is the host charge, and
    charge and incident are read at the fixed decoded source vertex.
    The three boundary hypotheses are supplied by the graph proof. -/
theorem defect (role : W → Slot E J) (mark : (E → J) → W → Bool)
    (x : E → J) (y : E → J → Bool) (bd : (W → Bit) →ₗ[Bit] Bit)
    (c z live charge : Bit) (incident : E → Bit)
    (initial : c + bd (base role) = z)
    (shift : bd (move role (mark x)) = z + live*charge)
    (route : ∀ f, bd (path role (mark x) x f) = live*incident f) :
    c + bd (fun w => bit (left role mark x w && right role y w)) =
      live * (charge + ∑ f, bit (y f (x f)) * incident f) := by
  rw [wires, map_add, map_add, map_sum, shift, ← add_assoc, ← add_assoc, initial]
  have cancel : z + z = 0 := by rw [← two_mul, show (2:Bit) = 0 by decide, zero_mul]
  rw [← add_assoc, cancel, zero_add, mul_add, Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro f _
  rw [map_smul, route, smul_eq_mul]
  ring

end ProductCheck
#print axioms ProductCheck.wires
#print axioms ProductCheck.defect

namespace ProductCheck
/-- Use predicates for the two sides of a rectangle. Children have smaller
    indices. Their rectangles may include pairs outside the parent. -/
structure Cover {X Y Z : Type} (R : X → Y → Z → Prop) (s : ℕ) where
  row : Fin s → X → Prop
  col : Fin s → Y → Prop
  root : Fin s
  fullRow : ∀ x, row root x
  fullCol : ∀ y, col root y
  node : ∀ i, (∃ z, ∀ x y, row i x → col i y → R x y z) ∨
    ∃ a b, a < i ∧ b < i ∧ ∀ x y, row i x → col i y →
      (row a x ∧ col a y) ∨ (row b x ∧ col b y)

/-- Keep the same physical index type, including empty preimages. -/
def pullback {X Y Z X' Y' Z' : Type} {s : ℕ} {R : X → Y → Z → Prop}
    {S : X' → Y' → Z' → Prop} (w : Cover R s)
    (f : X' → X) (g : Y' → Y) (decode : Z → Z')
    (ok : ∀ x y z, R (f x) (g y) z → S x y (decode z)) : Cover S s where
  row i x := w.row i (f x)
  col i y := w.col i (g y)
  root := w.root
  fullRow x := w.fullRow (f x)
  fullCol y := w.fullCol (g y)
  node := by
    intro i
    rcases w.node i with ⟨z, h⟩ | ⟨a, b, ai, bi, covers⟩
    · exact .inl ⟨decode z, fun x y hx hy => ok x y z (h (f x) (g y) hx hy)⟩
    · exact .inr ⟨a, b, ai, bi, fun x y => covers (f x) (g y)⟩

end ProductCheck

#print axioms ProductCheck.pullback
