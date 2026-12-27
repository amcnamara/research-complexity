import Std

/- Finite rank accounting for edges.md. All scores are natural numbers.
   No vector space, matrix family or probabilistic rank estimate is assumed
   by the averaging theorem beyond the stated one-step hypotheses. -/
namespace EdgeHybrid

def parity : List Bool → Bool
  | [] => false
  | x :: xs => xor x (parity xs)

/-- XOR the parity bank with all replies except one at a fixed offset. -/
theorem readSecond (left right : List Bool) (x : Bool) :
    xor (parity (left ++ (x :: right))) (parity (left ++ right)) = x := by
  induction left with
  | nil => simp [parity]
  | cons y ys ih =>
    have cancel (a b c : Bool) : xor (xor a b) (xor a c) = xor b c := by
      cases a <;> cases b <;> cases c <;> rfl
    simp only [List.cons_append, parity, cancel]
    exact ih

structure Stage (α : Type) where
  initial : α
  options : List α
  loss : Nat

variable {α : Type}

def initial (ss : List (Stage α)) := ss.map Stage.initial

def count : List (Stage α) → Nat
  | [] => 1
  | s :: ss => count ss * s.options.length

def budget : List (Stage α) → Nat
  | [] => 0
  | s :: ss => budget ss + s.loss

/-- Unnormalized sum over the Cartesian product, keeping multiplicities. -/
def total : List (Stage α) → (List α → Nat) → Nat
  | [], r => r []
  | s :: ss, r => (s.options.map fun x => total ss (fun xs => r (x :: xs))).sum

/-- The step compares the current ideal block against its actual choices
    while later blocks remain ideal. Earlier choices are already fixed. -/
def localOK (s : Stage α) (r : α → Nat) : Prop :=
  s.options.length * r s.initial ≤ (s.options.map r).sum + s.options.length * s.loss

/-- A common upper bound on the old rank and lower bound in expectation
    up to loss on the new rank suffice. In the application the bound is
    the other columns' rank plus the capacity of the projected block. -/
theorem viaCapacity (s : Stage α) (r : α → Nat) (cap : Nat)
    (old : r s.initial ≤ cap)
    (fresh : s.options.length * cap ≤ (s.options.map r).sum + s.options.length * s.loss) :
    localOK s r :=
  Nat.le_trans (Nat.mul_le_mul_left _ old) fresh

def steps : List (Stage α) → (List α → Nat) → Prop
  | [], _ => True
  | s :: ss, r =>
    localOK s (fun x => r (x :: initial ss)) ∧
    ∀ x ∈ s.options, steps ss (fun xs => r (x :: xs))

private theorem accumulate (l : List α) (r t : α → Nat) (m h : Nat)
    (H : ∀ x ∈ l, m * r x ≤ t x + m * h) :
    m * (l.map r).sum ≤ (l.map t).sum + m * l.length * h := by
  induction l with
  | nil => simp
  | cons x xs ih =>
    have head := H x (by simp)
    have tail := ih (fun y hy => H y (List.mem_cons_of_mem x hy))
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.mul_add,
      Nat.mul_one, Nat.add_mul]
    omega

/-- The losses add even when the score of an individual replacement
    depends on every other column. The count includes repeated choices. -/
theorem replacement (ss : List (Stage α)) (r : List α → Nat) (H : steps ss r) :
    count ss * r (initial ss) ≤ total ss r + count ss * budget ss := by
  induction ss generalizing r with
  | nil => simp [count, total, budget, initial]
  | cons s ss ih =>
    simp only [steps] at H
    let a : α → Nat := fun x => r (x :: initial ss)
    let b : α → Nat := fun x => total ss (fun xs => r (x :: xs))
    have localStep : s.options.length * a s.initial ≤
        (s.options.map a).sum + s.options.length * s.loss := H.1
    have later := accumulate s.options a b (count ss) (budget ss)
      (fun x hx => ih (fun xs => r (x :: xs)) (H.2 x hx))
    change count ss * s.options.length * a s.initial ≤
      (s.options.map b).sum + count ss * s.options.length * (budget ss + s.loss)
    calc
      _ = count ss * (s.options.length * a s.initial) := Nat.mul_assoc _ _ _
      _ ≤ count ss * ((s.options.map a).sum + s.options.length * s.loss) :=
        Nat.mul_le_mul_left _ localStep
      _ = count ss * (s.options.map a).sum + count ss * s.options.length * s.loss := by
        rw [Nat.mul_add, Nat.mul_assoc]
      _ ≤ ((s.options.map b).sum + count ss * s.options.length * budget ss) +
          count ss * s.options.length * s.loss := Nat.add_le_add_right later _
      _ = _ := by rw [Nat.mul_add, Nat.add_assoc]

#print axioms readSecond
#print axioms viaCapacity
#print axioms replacement
end EdgeHybrid
