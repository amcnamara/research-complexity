import Std

namespace DegreeSweep

def total (f : Nat → Nat) (shift : Nat) (xs : List Nat) :=
  (xs.map fun x => f (x + shift)).sum

theorem step (f : Nat → Nat) (B : Nat) (inc : ∀ x y, x ≤ y → f x ≤ f y)
    (bounded : ∀ x, f x ≤ B) (s : Nat) (xs : List Nat)
    (ord : xs.Pairwise (· < ·)) (a : Nat) (low : ∀ x ∈ xs, a ≤ x) :
    total f (s+1) xs + f (a+s) ≤ total f s xs + B := by
  induction xs generalizing a with
  | nil => simpa [total] using bounded (a+s)
  | cons x xs ih =>
    have pair := List.pairwise_cons.mp ord
    have h := ih pair.2 (x+1) (fun y hy => pair.1 y hy)
    have hx := inc (a+s) (x+s) (Nat.add_le_add_right (low x List.mem_cons_self) s)
    rw [show x+1+s = x+(s+1) by omega] at h
    simp only [total, List.map_cons, List.sum_cons] at h ⊢
    omega

/-- Multiply every orbit mean by the number of relabellings.
    Distinct ordered starts charge each step at most once per unit of shift. -/
theorem displacement (f : Nat → Nat) (B : Nat) (inc : ∀ x y, x ≤ y → f x ≤ f y)
    (bounded : ∀ x, f x ≤ B) (s d : Nat) (xs : List Nat)
    (ord : xs.Pairwise (· < ·)) :
    total f (s+d) xs ≤ total f s xs + d*B := by
  induction d with
  | zero => simp
  | succ d ih =>
    have h := step f B inc bounded (s+d) xs ord 0 (fun x _ => Nat.zero_le x)
    rw [Nat.succ_mul, ← Nat.add_assoc s d 1]
    omega

theorem indexOrder {m i j p q : Nat} (pos : 0 < m) (hp : p ≤ m) (h : i < j) :
    2*m*i + p < 2*m*j + q := by
  have hi := Nat.mul_le_mul_left (2*m) (show i+1 ≤ j from h)
  rw [Nat.mul_succ] at hi
  omega

#print axioms displacement
#print axioms indexOrder
end DegreeSweep
