import Mathlib.Data.Nat.Choose.Basic

/- Finite binary separating tree. A branch with two children of test depth
at least d supports test depth d+1. The child labels may be exchanged. -/
namespace UnitTree

inductive Tree where
  | leaf
  | fork (left right : Tree)

def leaves : Tree → ℕ
  | .leaf => 1
  | .fork a b => leaves a + leaves b

/-- A certificate of the height and complete test depth bounds. -/
inductive Bound : Tree → ℕ → ℕ → Prop where
  | leaf (h d : ℕ) : Bound .leaf h d
  | left {a b h d} : Bound a h d → Bound b h (d+1) → Bound (.fork a b) (h+1) (d+1)
  | right {a b h d} : Bound a h (d+1) → Bound b h d → Bound (.fork a b) (h+1) (d+1)

def cap : ℕ → ℕ → ℕ
  | _, 0 => 1
  | h, d+1 => cap h d + h.choose (d+1)

theorem positive (h d : ℕ) : 1 ≤ cap h d := by
  induction d with
  | zero => exact Nat.le_refl 1
  | succ d ih => exact Nat.le_trans ih (Nat.le_add_right _ _)

theorem pascal (h d : ℕ) : cap (h+1) (d+1) = cap h d + cap h (d+1) := by
  induction d with
  | zero => simp [cap, Nat.choose_succ_succ]
  | succ d ih =>
    rw [cap, ih, Nat.choose_succ_succ]
    change cap h d + cap h (d+1) + (h.choose (d+1) + h.choose (d+2)) =
      cap h (d+1) + (cap h (d+1) + h.choose (d+2))
    have hs : cap h (d+1) = cap h d + h.choose (d+1) := rfl
    omega

theorem size {t h d} (b : Bound t h d) : leaves t ≤ cap h d := by
  induction b with
  | leaf h d => exact positive h d
  | left _ _ ih jh =>
    rw [leaves, pascal]
    exact Nat.add_le_add ih jh
  | right _ _ ih jh =>
    rw [leaves, pascal, Nat.add_comm (leaves _)]
    exact Nat.add_le_add jh ih

#print axioms pascal
#print axioms size

end UnitTree
