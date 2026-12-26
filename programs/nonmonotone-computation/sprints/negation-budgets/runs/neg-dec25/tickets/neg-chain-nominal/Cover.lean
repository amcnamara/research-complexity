import Std

/-! Weighted covering estimate used for the side lower bound.
    Only prefixes of length k are inspected. The integer score scales
    the factor 4^(-distance) by 4^k. -/

namespace NominalCover

abbrev Bits := Nat → Bool

def cons (b : Bool) (x : Bits) : Bits
  | 0 => b
  | i+1 => x i

def tail (x : Bits) : Bits := fun i => x (i+1)

def dist : Nat → Bits → Bits → Nat
  | 0, _, _ => 0
  | k+1, x, y => (if x 0 = y 0 then 0 else 1) + dist k (tail x) (tail y)

def score : Nat → Bits → Bits → Nat
  | 0, _, _ => 1
  | k+1, x, y => (if x 0 = y 0 then 4 else 1) * score k (tail x) (tail y)

theorem scale (k : Nat) (x y : Bits) : 4^dist k x y * score k x y = 4^k := by
  induction k generalizing x y with
  | zero => rfl
  | succ k ih =>
    rw [dist, score, Nat.pow_add, Nat.pow_succ, ← ih (tail x) (tail y)]
    split <;> simp only [Nat.pow_zero, Nat.pow_one, Nat.one_mul] <;> ac_rfl

def mass : Nat → (Bits → Nat) → Nat
  | 0, f => f (fun _ => false)
  | k+1, f => mass k (fun x => f (cons false x)) + mass k (fun x => f (cons true x))

theorem mono (k : Nat) (f g : Bits → Nat) (h : ∀ x, f x ≤ g x) :
    mass k f ≤ mass k g := by
  induction k generalizing f g with
  | zero => exact h _
  | succ k ih =>
    rw [mass,mass]
    exact Nat.add_le_add (ih _ _ (fun x => h (cons false x)))
      (ih _ _ (fun x => h (cons true x)))

theorem add (k : Nat) (f g : Bits → Nat) :
    mass k (fun x => f x + g x) = mass k f + mass k g := by
  induction k generalizing f g with
  | zero => rfl
  | succ k ih =>
    simp only [mass, ih]
    ac_rfl

theorem times (k a : Nat) (f : Bits → Nat) :
    mass k (fun x => a * f x) = a * mass k f := by
  induction k generalizing f with
  | zero => rfl
  | succ k ih => simp only [mass, ih, Nat.mul_add]

theorem flat (k a : Nat) : mass k (fun _ => a) = 2^k * a := by
  induction k with
  | zero => simp [mass]
  | succ k ih =>
    rw [mass, ih, Nat.pow_succ, Nat.mul_comm (2^k) 2, Nat.mul_assoc]
    omega

theorem single (k : Nat) (y : Bits) :
    mass k (fun x => score k x y) = 5^k := by
  induction k generalizing y with
  | zero => rfl
  | succ k ih =>
    rw [mass]
    have t (b : Bool) (x : Bits) : tail (cons b x) = x := rfl
    have h (b : Bool) (x : Bits) : cons b x 0 = b := rfl
    simp only [score, t, h, times, ih]
    cases y 0 <;> simp [Nat.pow_succ] <;> omega

def total (k : Nat) (x : Bits) : List Bits → Nat
  | [] => 0
  | y :: ys => score k x y + total k x ys

theorem included (k : Nat) (x y : Bits) (ys : List Bits) (hy : y ∈ ys) :
    score k x y ≤ total k x ys := by
  induction ys with
  | nil => contradiction
  | cons a rest ih =>
    rw [total]
    rcases List.mem_cons.mp hy with rfl|mem
    · omega
    · have := ih mem
      omega

theorem combined (k : Nat) (ys : List Bits) :
    mass k (fun x => total k x ys) = ys.length * 5^k := by
  induction ys with
  | nil => simp [total, flat]
  | cons y ys ih =>
    simp only [total, add, single, ih, List.length_cons, Nat.succ_mul]
    omega

theorem covering (k n u : Nat) (ys : List Bits)
    (size : ys.length ≤ 2^(2*n))
    (cover : ∀ x : Bits, ∃ y ∈ ys, dist k x y ≤ 2*n+u) :
    8^k ≤ 2^(6*n+2*u) * 5^k := by
  have point (x : Bits) : 4^k ≤ 4^(2*n+u) * total k x ys := by
    obtain ⟨y, mem, near⟩ := cover x
    rw [← scale k x y]
    exact Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) near) (included k x y ys mem)
  have h := mono k (fun _ => 4^k) (fun x => 4^(2*n+u) * total k x ys) point
  rw [flat, times, combined, ← Nat.mul_pow] at h
  have eq : 4^(2*n+u) * 2^(2*n) = 2^(6*n+2*u) := by
    change (2^2)^(2*n+u) * 2^(2*n) = _
    rw [← Nat.pow_mul, ← Nat.pow_add]
    congr 1
    omega
  rw [← eq, Nat.mul_assoc]
  exact Nat.le_trans h (Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ size))

theorem sideBound (k n u : Nat) (ys : List Bits)
    (size : ys.length ≤ 2^(2*n))
    (cover : ∀ x : Bits, ∃ y ∈ ys, dist k x y ≤ 2*n+u) :
    k ≤ 9*n+3*u := by
  have h := Nat.pow_le_pow_left (covering k n u ys size cover) 3
  rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm k 3, Nat.pow_mul] at h
  have low := Nat.pow_le_pow_left (show (2:Nat)^2 * 5^3 ≤ 8^3 by decide) k
  rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm 3 k] at low
  rw [← Nat.pow_mul 2 (6*n+2*u) 3, ← Nat.pow_mul 5 k 3] at h
  have bound := Nat.le_of_mul_le_mul_right (Nat.le_trans low h) (Nat.pow_pos (by decide))
  apply Nat.le_of_not_lt
  intro gap
  have more : (6*n+2*u)*3 + 1 ≤ 2*k := by omega
  have large := Nat.pow_le_pow_right (show 0 < (2:Nat) by decide) more
  rw [Nat.pow_succ] at large
  have pos := Nat.pow_pos (n := (6*n+2*u)*3) (show 0 < (2:Nat) by decide)
  omega

end NominalCover

#print axioms NominalCover.covering
#print axioms NominalCover.sideBound
