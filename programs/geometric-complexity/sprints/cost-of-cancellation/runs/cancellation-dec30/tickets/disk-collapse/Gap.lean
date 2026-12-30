import Std

/-!
For the two arms of one side pivot, count the moves ending with both
lengths positive. Once the interval argument identifies those moves with
new disconnected side readings, the sharp cost is the shorter arm.
The last theorem gives a supporting-line lower bound for a whole strip.
-/

namespace MarkedDisk

inductive Walk : Nat → Nat → Nat → Prop
  | start : Walk 0 0 0
  | left {u v c} : Walk u v c → Walk (u+1) v (c + if v = 0 then 0 else 1)
  | right {u v c} : Walk u v c → Walk u (v+1) (c + if u = 0 then 0 else 1)

theorem least {u v c} (w : Walk u v c) : min u v ≤ c := by
  induction w with
  | start => decide
  | left _ ih => split <;> omega
  | right _ ih => split <;> omega

theorem firstLeft (u v : Nat) : Walk u v (if u = 0 then 0 else v) := by
  induction v with
  | zero =>
    simp
    induction u with
    | zero => exact .start
    | succ u ih => simpa using Walk.left ih
  | succ v ih =>
    have h := Walk.right ih
    by_cases hu : u = 0 <;> simpa [hu] using h

theorem reverse {u v c} (w : Walk u v c) : Walk v u c := by
  induction w with
  | start => exact .start
  | left _ ih => exact .right ih
  | right _ ih => exact .left ih

theorem attain (u v : Nat) : Walk u v (min u v) := by
  rcases Nat.le_total v u with h|h
  · have e : min u v = (if u = 0 then 0 else v) := by split <;> omega
    rw [e]
    exact firstLeft u v
  · have e : min u v = (if v = 0 then 0 else u) := by split <;> omega
    rw [e]
    exact reverse (firstLeft v u)

def pairs : Nat → Nat
  | 0 => 0
  | t+1 => pairs t + t

theorem support (q t : Nat) : q * t ≤ pairs t + pairs (q+1) := by
  induction q generalizing t with
  | zero => simp
  | succ q ih =>
    cases t with
    | zero => simp
    | succ t =>
      have h := ih t
      rw [Nat.succ_mul, Nat.mul_succ]
      simp only [pairs] at h ⊢
      omega

def gap (u v : Nat) := pairs u + pairs v + u + v + min u v

theorem shift (u v : Nat) :
    gap u v + 1 = pairs (max u v + 1) + pairs (min u v + 2) := by
  unfold gap
  rcases Nat.le_total u v with h|h
  · rw [Nat.max_eq_right h, Nat.min_eq_left h]
    simp only [pairs]
    omega
  · rw [Nat.max_eq_left h, Nat.min_eq_right h]
    simp only [pairs]
    omega

theorem gapBound (q u v : Nat) :
    q * (u+v+3) ≤ gap u v + 1 + 2 * pairs (q+1) := by
  have e : u+v+3 = (max u v + 1) + (min u v + 2) := by omega
  rw [e, Nat.mul_add, shift]
  have h := support q (max u v + 1)
  have k := support q (min u v + 2)
  omega

def weight : List (Nat × Nat) → Nat
  | [] => 0
  | (u, v) :: xs => (u+v+3) + weight xs

def cost : List (Nat × Nat) → Nat
  | [] => 0
  | (u, v) :: xs => gap u v + cost xs

-- The argument of q is the number of triangles plus twice the side pivots.
theorem strip (q a b : Nat) (xs : List (Nat × Nat)) :
    q * (a+b+weight xs) ≤ pairs a + pairs b + cost xs + xs.length +
        (2 * xs.length + 2) * pairs (q+1) := by
  induction xs with
  | nil =>
    have h := support q a
    have k := support q b
    simp only [cost, weight, List.length_nil, Nat.mul_add, Nat.add_zero, Nat.mul_zero]
    omega
  | cons p xs ih =>
    obtain ⟨u,v⟩ := p
    have h := gapBound q u v
    rw [weight, cost, List.length_cons, ← Nat.add_assoc, Nat.add_right_comm (a+b),
        Nat.mul_add q (a+b+weight xs)]
    rw [show 2 * (xs.length + 1) + 2 = (2 * xs.length + 2) + 2 by omega, Nat.add_mul]
    omega

#print axioms least
#print axioms attain
#print axioms strip

end MarkedDisk
