import Std

/- Each cell holds an activity bit and a prefix parity bit.
   The final parity coordinate is printed first. -/
namespace ParityPath

abbrev Cell := Bool × Bool
def Word : List Bool → Type
  | [] => Unit
  | _ :: xs => Cell × Word xs

def first : (xs : List Bool) → Word xs → Bool
  | [], _ => false
  | _ :: _, (u, _) => u.1

def forward : (xs : List Bool) → Bool → Bool → Word xs → Word xs
  | [], _, _, _ => ()
  | x :: xs, t, a, ((u,b),w) => ((t, t && (a ^^ x)), forward xs u b w)

def backward : (xs : List Bool) → Word xs → Word xs
  | [], _ => ()
  | _ :: xs, ((u,b),w) =>
    ((u && first xs w, b && first xs w), backward xs w)

def path : (xs : List Bool) → Bool → Nat → Word xs
  | [], _, _ => ()
  | _ :: xs, _, 0 => ((false, false), path xs false 0)
  | x :: xs, a, j+1 => ((true, a ^^ x), path xs (a ^^ x) j)

theorem advance (xs : List Bool) (a : Bool) (j : Nat) :
    forward xs true a (path xs a j) = path xs a (j+1) := by
  have idle : ∀ ys : List Bool,
      forward ys false false (path ys false 0) = path ys false 0 := by
    intro ys
    induction ys with
    | nil => rfl
    | cons y ys ih => simp [path, forward, ih]
  induction xs generalizing a j with
  | nil => rfl
  | cons x xs ih =>
    cases j with
    | zero =>
      have h : path xs (a ^^ x) 0 = path xs false 0 := by cases xs <;> rfl
      simp [path, forward, idle, h]
    | succ j =>
      change ((true, true && (a ^^ x)), forward xs true (a ^^ x)
        (path xs (a ^^ x) j)) = ((true, a ^^ x), path xs (a ^^ x) (j+1))
      rw [ih]
      simp

theorem split_path (x : Bool) (xs : List Bool) (a : Bool) (w : Word (x :: xs)) :
    (∃ j, j < (x :: xs).length ∧ w = path (x :: xs) a j) ↔
    w = ((false,false), path xs false 0) ∨
    ∃ j, j < xs.length ∧ w = ((true,a ^^ x), path xs (a ^^ x) j) := by
  constructor
  · rintro ⟨_|j, h, hj⟩
    · exact Or.inl hj
    · exact Or.inr ⟨j, Nat.lt_of_succ_lt_succ h, hj⟩
  · rintro (h | ⟨j,h,hj⟩)
    · exact ⟨0, Nat.zero_lt_succ _, h⟩
    · exact ⟨j+1, Nat.succ_lt_succ h, hj⟩

/-- Tail validity is tested on all words, even inconsistent helpers. -/
theorem tails (x : Bool) (xs : List Bool) (t a : Bool) (v : Word (x :: xs)) :
    backward (x :: xs) (forward (x :: xs) t a v) = v ↔
    if t then ∃ j, j < (x :: xs).length ∧ v = path (x :: xs) a j
    else v = path (x :: xs) false 0 := by
  induction xs generalizing x t a with
  | nil =>
    obtain ⟨⟨u,b⟩,w⟩ := v
    change Unit at w
    cases w
    cases t <;> simp [forward, backward, first, split_path, path, eq_comm]
  | cons y ys ih =>
    obtain ⟨⟨u,b⟩,w⟩ := v
    change (((t && u, (t && (a ^^ x)) && u),
        backward (y :: ys) (forward (y :: ys) u b w)) = ((u,b), w)) ↔ _
    rw [Prod.mk.injEq, ih, split_path x (y :: ys)]
    cases t <;> cases u <;> cases b <;> cases x <;> cases a <;>
      simp [path, Word]

theorem edges (x : Bool) (xs : List Bool) (v w : Word (x :: xs)) :
    (forward (x :: xs) true false v = w ∧ backward (x :: xs) w = v) ↔
    ∃ j, j < (x :: xs).length ∧
      v = path (x :: xs) false j ∧ w = path (x :: xs) false (j+1) := by
  constructor
  · rintro ⟨rfl,h⟩
    obtain ⟨j,hj,rfl⟩ := (tails x xs true false v).mp h
    exact ⟨j,hj,rfl,advance _ _ _⟩
  · rintro ⟨j,hj,rfl,rfl⟩
    refine ⟨advance _ _ _, ?_⟩
    rw [← advance]
    exact (tails x xs true false _).mpr ⟨j,hj,rfl⟩

def last : (xs : List Bool) → Word xs → Bool
  | [], _ => false
  | [_], (u, _) => u.2
  | _ :: y :: ys, (_, w) => last (y :: ys) w

theorem colour (x : Bool) (xs : List Bool) (a : Bool) :
    last (x :: xs) (path (x :: xs) a (x :: xs).length) =
    (x :: xs).foldl Bool.xor a := by
  induction xs generalizing x a with
  | nil => rfl
  | cons y ys ih => exact ih y (a ^^ x)

#print axioms advance
#print axioms tails
#print axioms edges
#print axioms colour

end ParityPath
