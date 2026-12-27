import Std

namespace Tokens

variable {α : Type} (r : α → α → Int)

/-- Take r x y = -1 for a canonical-order inversion and +1 otherwise. -/
def one (x : α) : List α → Int
  | [] => 1
  | y :: ys => r x y * one x ys

def cross : List α → List α → Int
  | [], _ => 1
  | x :: xs, ys => one r x ys * cross xs ys

def sign : List α → Int
  | [] => 1
  | x :: xs => one r x xs * sign xs

theorem append_one (x : α) (xs ys : List α) :
    one r x (xs ++ ys) = one r x xs * one r x ys := by
  induction xs with
  | nil => simp [one]
  | cons y xs ih => simp [one, ih, Int.mul_assoc]

theorem append_sign (xs ys : List α) :
    sign r (xs ++ ys) = sign r xs * (cross r xs ys * sign r ys) := by
  induction xs with
  | nil => simp [sign, cross]
  | cons x xs ih =>
    rw [List.cons_append, sign, append_one, ih, sign, cross]
    ac_rfl

theorem perm_cross (xs ys more : List α) (h : xs.Perm ys) :
    cross r xs more = cross r ys more := by
  induction h with
  | nil => rfl
  | cons a h ih => simp only [cross, ih]
  | swap x y rest => simp only [cross]; ac_rfl
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

/-- Updating an exposed pair only needs the multiset of earlier tokens. -/
theorem extend (history canonical more : List α) (h : history.Perm canonical) :
    sign r (history ++ more) =
      sign r history * (cross r canonical more * sign r more) := by
  rw [append_sign, perm_cross r history canonical more h]

theorem pow_sum (z : Int) (u v : Nat) : z^(u + v) = z^u * z^v := by
  induction v with
  | zero => simp
  | succ v ih => rw [← Nat.add_assoc, Int.pow_succ, ih, Int.pow_succ, Int.mul_assoc]

variable (a b : α → Nat)

def count (c : α → Nat) : List α → Nat
  | [] => 0
  | x :: xs => c x + count c xs

/-- Relative-order flips between two adjacent vertex blocks.
    Use the two disjoint indicator functions of their tokens. -/
def flip (x y : α) : Int := r x y * (-1)^(a x * b y + b x * a y)

theorem flip_one (x : α) (xs : List α) :
    one (flip r a b) x xs =
      one r x xs * (-1)^(a x * count b xs + b x * count a xs) := by
  induction xs with
  | nil => simp [one, count]
  | cons y xs ih =>
    rw [one, ih, one, flip, count, count, Nat.mul_add, Nat.mul_add]
    simp only [pow_sum]
    ac_rfl

/-- Sorting adjacent records multiplies the coefficient by the parity
    of the product of their token counts, in any initial token order. -/
theorem swap_blocks (xs : List α)
    (separate : ∀ x : α, a x * b x = 0) :
    sign (flip r a b) xs = sign r xs * (-1)^(count a xs * count b xs) := by
  induction xs with
  | nil => simp [sign, count]
  | cons x xs ih =>
    rw [sign, flip_one, ih, sign, count, count, Nat.add_mul, Nat.mul_add,
      Nat.mul_add, separate, Nat.zero_add, Nat.mul_comm (count a xs) (b x)]
    simp only [pow_sum]
    ac_rfl

abbrev Token := Nat × Nat

def cmp (x y : Token) : Int :=
  if y.1 < x.1 ∨ (y.1 = x.1 ∧ y.2 < x.2) then -1 else 1

def atVertex (i : Nat) (x : Token) : Nat := if x.1 = i then 1 else 0

def rename (i : Nat) (x : Token) : Token :=
  (if x.1 = i then i+1 else if x.1 = i+1 then i else x.1, x.2)

theorem renamed_cmp (i : Nat) (x y : Token) :
    cmp (rename i x) (rename i y) = flip cmp (atVertex i) (atVertex (i+1)) x y := by
  by_cases a : x.1 = i <;> by_cases b : x.1 = i+1 <;>
    by_cases c : y.1 = i <;> by_cases d : y.1 = i+1 <;>
    first | (exfalso; omega) |
      (simp [cmp, rename, flip, atVertex, a, b, c, d] <;>
        repeat' first | rfl | split | contradiction | omega)

theorem renamed_one (i : Nat) (x : Token) (xs : List Token) :
    one cmp (rename i x) (xs.map (rename i)) =
      one (flip cmp (atVertex i) (atVertex (i+1))) x xs := by
  induction xs with
  | nil => rfl
  | cons y ys ih => rw [List.map_cons, one, ih, renamed_cmp, one]

theorem renamed_sign (i : Nat) (xs : List Token) :
    sign cmp (xs.map (rename i)) =
      sign (flip cmp (atVertex i) (atVertex (i+1))) xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih => rw [List.map_cons, sign, ih, renamed_one, sign]

theorem adjacent (i : Nat) (xs : List Token) :
    sign cmp (xs.map (rename i)) =
      sign cmp xs * (-1)^(count (atVertex i) xs * count (atVertex (i+1)) xs) := by
  rw [renamed_sign, swap_blocks]
  intro x
  simp only [atVertex]
  split <;> split <;> first | rfl | omega

#print axioms adjacent
#print axioms extend
#print axioms swap_blocks
end Tokens
