import Mathlib.Data.Bool.Basic
import Mathlib.Data.Int.Basic

/-! Actual mutuality and shared-label tests on the complete pair list.
Z is the space of verifier words, with zero word z₀. -/
namespace ActualPairs

variable {Z : Type}
abbrev Word (Z : Type) := Z × Bool × Bool
abbrev Gate (Z : Type) := Z → Bool → Bool

def succ (g : Gate Z) (x : Word Z) : Word Z :=
  (x.1, x.2.1, if g x.1 x.2.1 then true else !x.2.2)
def pred (g : Gate Z) (x : Word Z) : Word Z :=
  (x.1, x.2.1, if g x.1 x.2.1 then false else !x.2.2)

def root (z₀ : Z) : Word Z := (z₀, false, false)
def sink (z₀ : Z) : Word Z := (z₀, false, true)
def detached (z₀ : Z) : Word Z := (z₀, true, false)

def answer (z₀ : Z) (g : Gate Z) (x : Word Z) : Prop :=
  x ≠ root z₀ ∧ ¬ (pred g (succ g x) = x ↔ succ g (pred g x) = x)

theorem source (z₀ : Z) (g : Gate Z) (h : g z₀ false = true) :
    pred g (root z₀) = root z₀ ∧ succ g (root z₀) ≠ root z₀ ∧
    pred g (succ g (root z₀)) = root z₀ := by
  simp [pred, succ, root, h]

theorem active (z₀ : Z) (g : Gate Z) (x : Word Z) :
    answer z₀ g x ↔ x ≠ root z₀ ∧ g x.1 x.2.1 = true := by
  rcases x with ⟨z, t, j⟩
  cases h : g z t <;> cases j <;> simp [answer, pred, succ, h]

variable [DecidableEq Z]

def left (z₀ : Z) : Gate Z := fun z _ => decide (z = z₀)
def right (z₀ : Z) (u : Z → Bool) : Gate Z :=
  fun z t => if t then u z else decide (z = z₀)

theorem left_set (z₀ : Z) (x : Word Z) :
    answer z₀ (left z₀) x ↔ x.1 = z₀ ∧ (x.2.1 = true ∨ x.2.2 = true) := by
  rw [active]
  rcases x with ⟨z, t, j⟩
  cases t <;> cases j <;> simp [root, left]

theorem right_set (z₀ : Z) (u : Z → Bool) (y : Word Z) :
    answer z₀ (right z₀ u) y ↔ y = sink z₀ ∨ (y.2.1 = true ∧ u y.1 = true) := by
  rw [active]
  rcases y with ⟨z, t, j⟩
  cases t <;> cases j <;> simp [root, sink, right]

-- b is the baseline colour. The left label gives b only to the detached source among answers.
def common (z₀ : Z) (u : Z → Bool) (b : Bool) (x y : Word Z) : Prop :=
  answer z₀ (left z₀) x ∧ answer z₀ (right z₀ u) y ∧
    xor b x.2.2 = xor b y.2.1

theorem all_pairs (z₀ : Z) (u : Z → Bool) (b : Bool) (x y : Word Z) :
    common z₀ u b x y ↔
    (x = detached z₀ ∧ y = sink z₀) ∨
    (x.1 = z₀ ∧ x.2.2 = true ∧ y.2.1 = true ∧ u y.1 = true) := by
  rw [common, left_set, right_set]
  rcases x with ⟨v, a, j⟩
  rcases y with ⟨w, t, l⟩
  cases b <;> cases a <;> cases j <;> cases t <;> simp [detached, sink]

theorem unique (z₀ : Z) (u : Z → Bool) (b : Bool) (x y : Word Z)
    (h : ∀ z, u z = false) :
    common z₀ u b x y ↔ x = detached z₀ ∧ y = sink z₀ := by
  simp [all_pairs, h]

theorem mixed (z₀ : Z) (u : Z → Bool) (b : Bool) :
    (∃ x y, common z₀ u b x y ∧ xor b y.2.1 ≠ b) ↔ ∃ z, u z = true := by
  constructor
  · rintro ⟨x, y, hp, hc⟩
    rcases (all_pairs _ _ _ _ _).mp hp with ⟨_, rfl⟩ | h
    · simp [sink] at hc
    · exact ⟨y.1, h.2.2.2⟩
  · rintro ⟨z, hz⟩
    exact ⟨sink z₀, (z, true, false), (all_pairs _ _ _ _ _).mpr
      (Or.inr ⟨rfl, rfl, rfl, hz⟩), by simp⟩

def divergence (g : Gate Z) (v : Word Z) : ℤ :=
  (if succ g (pred g v) = v then 1 else 0) -
  (if pred g (succ g v) = v then 1 else 0)

theorem port (g : Gate Z) (z : Z) (t j : Bool) (h : g z t = true) :
    divergence g (z, t, j) = if j then 1 else -1 := by
  cases j <;> simp [divergence, pred, succ, h]

theorem negative (z₀ : Z) (u : Z → Bool) :
    divergence (left z₀) (detached z₀) * divergence (right z₀ u) (sink z₀) = -1 := by
  rw [detached, sink, port _ _ _ _ (by simp [left]), port _ _ _ _ (by simp [right])]
  decide

#print axioms source
#print axioms active
#print axioms all_pairs
#print axioms unique
#print axioms mixed
#print axioms port
#print axioms negative
end ActualPairs
