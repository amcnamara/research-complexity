import Mathlib.Data.List.Basic

namespace OrderPrice

structure Row (m : Nat) where
  rank : Fin m
  sign : Bool

variable {m : Nat}

def key (x : Row m) := 2 * x.rank.val + x.sign.toNat

def fall (x y : Row m) : Nat := if x.sign && !y.sign then 1 else 0

def loss (x y : Row m) : Nat :=
  if key y < key x then x.rank.val - y.rank.val + fall x y else 0

theorem step (x y : Row m) :
    fall x y + x.rank.val ≤ y.rank.val + loss x y := by
  unfold loss key fall
  cases hx : x.sign <;> cases hy : y.sign <;> simp <;> split <;> omega

/-- Both ranks belong to the numeric interval for their common prefix. -/
theorem prefix_bound (x y : Row m) (start width : Nat) (hw : 0 < width)
    (hx : x.rank.val < start + width) (hy : start ≤ y.rank.val) :
    loss x y ≤ width := by
  unfold loss fall
  split
  · split <;> omega
  · omega

def total (cost : Row m → Row m → Nat) (x : Row m) : List (Row m) → Nat
  | [] => 0
  | y :: tail => cost x y + total cost y tail

theorem budget (x : Row m) (xs : List (Row m)) :
    1 + total fall x xs + x.rank.val ≤ m + total loss x xs := by
  induction xs generalizing x with
  | nil => simp [total]; omega
  | cons y ys ih =>
    have h := step x y
    have ht := ih y
    simp only [total]
    omega

#print axioms step
#print axioms prefix_bound
#print axioms budget
end OrderPrice
