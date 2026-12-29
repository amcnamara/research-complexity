import Std

namespace ForwardSupport

variable {α β : Type}

def total (xs : List α) (f : α → Nat) := (xs.map f).sum

theorem add (xs : List α) (f g : α → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  unfold total
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    omega

theorem mult (xs : List α) (c : Nat) (f : α → Nat) :
    total xs (fun x => c * f x) = c * total xs f := by
  unfold total
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, Nat.mul_add, ih]

theorem const (xs : List α) (c : Nat) : total xs (fun _ => c) = xs.length * c := by
  unfold total
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul, ih]
    omega

theorem bound (xs : List α) {f g : α → Nat} (h : ∀ x ∈ xs, f x ≤ g x) :
    total xs f ≤ total xs g := by
  unfold total
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (h x (by simp)) (ih (fun y hy => h y (by simp [hy])))

theorem swap (xs : List α) (ys : List β) (f : α → β → Nat) :
    total xs (fun x => total ys (f x)) = total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil => simp only [show ∀ g : α → Nat, total [] g = 0 from fun _ => rfl, const, Nat.mul_zero]
  | cons x xs ih =>
    have unroll (g : α → Nat) : total (x::xs) g = g x + total xs g := by simp [total]
    simp only [unroll]
    rw [add, ih]

-- d marks changes in the input to the backward map, b marks
-- changes in its output. occ counts physical reads with multiplicity.
theorem changed (coords : List α) (d b : α → Nat) (occ : α → α → Nat)
    (charge : ∀ i ∈ coords, b i ≤ total coords (fun j => d j * occ i j))
    (cap : ∀ j ∈ coords, total coords (fun i => occ i j) ≤ 3) :
    total coords b ≤ 3 * total coords d := by
  calc
    _ ≤ total coords (fun i => total coords (fun j => d j * occ i j)) := bound coords charge
    _ = total coords (fun j => total coords (fun i => d j * occ i j)) :=
      swap coords coords (fun i j => d j * occ i j)
    _ ≤ total coords (fun j => 3 * d j) := by
      apply bound
      intro j hj
      rw [mult, Nat.mul_comm 3]
      exact Nat.mul_le_mul_left _ (cap j hj)
    _ = _ := mult _ _ _

-- For the disagreement distribution, each potentially nonzero
-- coordinate appears on at least 1/K of the samples.
theorem live (coords : List α) (samples : List β) (one : α → β → Nat)
    (K R : Nat) (pos : 0 < samples.length)
    (visible : ∀ i ∈ coords, samples.length ≤ K * total samples (one i))
    (small : ∀ x ∈ samples, total coords (fun i => one i x) ≤ R) :
    coords.length ≤ K * R := by
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    coords.length * samples.length = total coords (fun _ => samples.length) :=
      (const _ _).symm
    _ ≤ total coords (fun i => K * total samples (one i)) := bound coords visible
    _ = K * total samples (fun x => total coords (fun i => one i x)) := by
      rw [mult, swap]
    _ ≤ K * total samples (fun _ => R) := Nat.mul_le_mul_left _ (bound samples small)
    _ = K * R * samples.length := by rw [const, Nat.mul_comm samples.length, Nat.mul_assoc]

#print axioms changed
#print axioms live
end ForwardSupport
