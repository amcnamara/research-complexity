import Mathlib.Tactic.Ring

/-! An OR with two independent reported children. -/
namespace ForkCharge

def eitherBit (x y : ℤ) : ℤ := 1 - (1-x)*(1-y)

def faults (a b z : ℤ) : ℤ :=
  a*(1-z) + (1-a)*b*(1-z) - (1-a)*(1-b)*z

theorem fork (u v a b z : ℤ) :
    eitherBit u v - z =
      (1-b)*(u-a) + (1-u)*(v-b) + faults a b z := by
  unfold eitherBit faults
  ring

/-- At a leaf the report is the leaf itself. At a fork it is arbitrary. -/
inductive Tree where
  | leaf (mark : ℤ)
  | join (z : ℤ) (l r : Tree)

def report : Tree → ℤ
  | .leaf x => x
  | .join z _ _ => z

def empty : Tree → ℤ
  | .leaf x => 1-x
  | .join _ l r => empty l * empty r

def repair : Tree → ℤ
  | .leaf _ => 0
  | .join z l r => (1-report r)*repair l + empty l*repair r +
                    faults (report l) (report r) z

theorem allReports (t : Tree) : repair t = 1 - empty t - report t := by
  induction t with
  | leaf x => simp only [repair, empty, report]; ring
  | join z l r il ir =>
    simp only [repair, report, empty, il, ir, faults]
    ring

def leaves : Tree → ℕ
  | .leaf _ => 1
  | .join _ l r => leaves l + leaves r

def uses : Tree → ℕ
  | .leaf _ => 0
  | .join _ l r => uses l + uses r + 3

theorem price (t : Tree) : uses t + 3 = 3 * leaves t := by
  induction t with
  | leaf _ => rfl
  | join z l r il ir =>
    rw [uses, leaves, Nat.mul_add, ← il, ← ir]
    omega

end ForkCharge

#print axioms ForkCharge.fork
#print axioms ForkCharge.allReports
#print axioms ForkCharge.price
