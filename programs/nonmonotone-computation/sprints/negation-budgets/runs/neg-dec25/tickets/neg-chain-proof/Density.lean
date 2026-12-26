import Std

/-! Directed grids under sampling with replacement. List sums through swap
    adapted from neg-chain-distance/Count.lean at 40f2423b3. -/

namespace GridDensity

variable {I J : Type}

def total (xs : List I) (f : I → Nat) := (xs.map f).sum

theorem zero (f : I → Nat) : total [] f = 0 := rfl
theorem step (x : I) (xs : List I) (f : I → Nat) :
    total (x::xs) f = f x + total xs f := rfl

theorem add (xs : List I) (f g : I → Nat) :
    total xs (fun i => f i + g i) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [step, step, step, ih]
    omega

theorem mul (xs : List I) (c : Nat) (f : I → Nat) :
    total xs (fun i => c * f i) = c * total xs f := by
  induction xs with
  | nil => simp [zero]
  | cons x xs ih => rw [step, ih, step, Nat.mul_add]

theorem const (xs : List I) (c : Nat) :
    total xs (fun _ => c) = xs.length * c := by
  induction xs with
  | nil => simp [zero]
  | cons x xs ih => rw [step, ih, List.length_cons, Nat.succ_mul, Nat.add_comm]

theorem mono (xs : List I) (f g : I → Nat) (le : ∀ x ∈ xs, f x ≤ g x) :
    total xs f ≤ total xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    rw [step, step]
    exact Nat.add_le_add (le _ (List.mem_cons_self ..))
      (ih (fun y mem => le y (List.mem_cons_of_mem _ mem)))

theorem swap (xs : List I) (ys : List J) (f : I → J → Nat) :
    total xs (fun x => total ys (f x)) =
    total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil => simp [zero, const]
  | cons x xs ih =>
    simp only [step, ih]
    exact (add ys (f x) _).symm

theorem twice (a b : Nat) : a*b + a*b ≤ a*a + b*b := by
  have h (x y : Nat) (le : x ≤ y) : x*y + x*y ≤ x*x + y*y := by
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le le
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm k x]
    omega
  rcases Nat.le_total a b with ab | ba
  · exact h _ _ ab
  · rw [Nat.mul_comm a b, Nat.add_comm (a*a)]
    exact h _ _ ba

theorem square (xs : List I) (f : I → Nat) :
    total xs f * total xs f ≤ xs.length * total xs (fun x => f x * f x) := by
  induction xs with
  | nil => simp [zero]
  | cons x xs ih =>
    have h := mono xs (fun y => f x * f y + f x * f y)
      (fun y => f x * f x + f y * f y) (fun y _ => twice (f x) (f y))
    rw [add, add, mul, const] at h
    rw [step, step, List.length_cons, Nat.succ_mul]
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm (total xs f) (f x)]
    omega

theorem power (xs : List I) (f : I → Nat) (k : Nat) :
    (total xs f)^(2^k) ≤ xs.length^(2^k-1) * total xs (fun x => f x^(2^k)) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have pos : 0 < 2^k := Nat.pow_pos (by decide)
    have e : 2^(k+1)-1 = (2^k-1)+(2^k-1)+1 := by
      rw [Nat.pow_succ]
      omega
    rw [e, Nat.pow_succ, Nat.mul_two, Nat.pow_add, Nat.pow_succ, Nat.pow_add]
    simp only [Nat.pow_add]
    apply Nat.le_trans (Nat.mul_le_mul ih ih)
    rw [Nat.mul_mul_mul_comm, Nat.mul_assoc (_ * _) xs.length]
    exact Nat.mul_le_mul_left _ (square xs (fun x => f x^(2^k)))

def tuples (xs : List I) : Nat → List (List I)
  | 0 => [[]]
  | n+1 => xs.flatMap fun x => (tuples xs n).map (List.cons x)

def product : List I → (I → Nat) → Nat
  | [], _ => 1
  | x::xs, f => f x * product xs f

theorem len (xs : List I) (n : Nat) :
    (tuples xs n).length = xs.length^n := by
  induction n with
  | zero => simp [tuples]
  | succ n ih =>
    simp only [tuples, List.length_flatMap, List.length_map, ih]
    change total xs (fun _ => xs.length^n) = _
    rw [const, Nat.pow_succ, Nat.mul_comm]

theorem pack (xs : List I) (n : Nat) (f : I → Nat) :
    total (tuples xs n) (fun u => product u f) = total xs f ^ n := by
  induction n with
  | zero => simp [tuples, total, product]
  | succ n ih =>
    have h (ys : List I) :
        total (ys.flatMap fun y => (tuples xs n).map (List.cons y))
          (fun u => product u f) =
        total ys f * total (tuples xs n) (fun u => product u f) := by
      induction ys with
      | nil => simp [zero]
      | cons y ys hyp =>
        rw [step, Nat.add_mul, ← hyp]
        have app (a b : List (List I)) :
            total (a ++ b) (fun u => product u f) =
            total a (fun u => product u f) + total b (fun u => product u f) := by
          induction a with
          | nil => simp [zero]
          | cons t a i => simp only [List.cons_append, step, i, Nat.add_assoc]
        rw [List.flatMap_cons, app, ← mul]
        simp [total, product, Function.comp_def]
    rw [tuples, h, ih, Nat.pow_succ, Nat.mul_comm]

def hits (xs : List I) (ys : List J) (f : I → J → Nat) :=
  total xs (fun x => total ys (f x))

def across (f : I → J → Nat) (us : List J) (x : I) := product us (f x)

theorem expand (xs : List I) (ys : List J) (f : I → J → Nat) (k : Nat) :
    hits xs ys f ^ (2^k) ≤
    xs.length^(2^k-1) * hits (tuples ys (2^k)) xs (across f) := by
  unfold hits
  apply Nat.le_trans (power xs (fun x => total ys (f x)) k)
  apply Nat.le_of_eq
  rw [swap (tuples ys _) xs (across f)]
  simp only [across, pack]

/-- For zero-one f the last hit count is the number of all-one grids.
    Dividing by the total sample count gives the grid probability bound. -/
theorem grid (xs : List I) (ys : List J) (f : I → J → Nat) (k : Nat) :
    let l := 2^k
    hits xs ys f ^ (l*l) ≤ (xs.length*ys.length)^(l*(l-1)) *
      hits (tuples xs l) (tuples ys l) (across (across f)) := by
  dsimp only
  rw [Nat.pow_mul]
  apply Nat.le_trans (Nat.pow_le_pow_left (expand xs ys f k) (2^k))
  rw [Nat.mul_pow]
  apply Nat.le_trans (Nat.mul_le_mul_left _ (expand (tuples ys (2^k)) xs (across f) k))
  apply Nat.le_of_eq
  rw [len, ← Nat.mul_assoc, ← Nat.pow_mul, ← Nat.pow_mul,
      Nat.mul_comm (2^k-1), Nat.mul_pow]

#print axioms grid
end GridDensity
