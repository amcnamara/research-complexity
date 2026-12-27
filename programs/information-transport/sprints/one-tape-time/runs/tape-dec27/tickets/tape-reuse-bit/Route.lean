import Std

/-! Routing on 2*h indices. Work in counts, without a probability library. -/
namespace LastBit

def total : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n+1, f => total n f + f n

private theorem bound {f g : Nat → Nat} (n : Nat) (h : ∀ i, i < n → f i ≤ g i) :
    total n f ≤ total n g := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih =>
    rw [total, total]
    exact Nat.add_le_add (ih fun i hi => h i (by omega)) (h n (by omega))

private theorem same {f g : Nat → Nat} (n : Nat) (h : ∀ i, i < n → f i = g i) :
    total n f = total n g := by
  exact Nat.le_antisymm (bound n fun i hi => Nat.le_of_eq (h i hi))
    (bound n fun i hi => Nat.le_of_eq (h i hi).symm)

private theorem plus (n : Nat) (f g : Nat → Nat) :
    total n (fun i => f i + g i) = total n f + total n g := by
  induction n with
  | zero => rfl
  | succ n ih => rw [total, total, total, ih]; omega

private theorem fixed (n a : Nat) : total n (fun _ => a) = n*a := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, ih, Nat.succ_mul]

private theorem scale (n a : Nat) (f : Nat → Nat) :
    total n (fun i => a * f i) = a * total n f := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, total, ih, Nat.mul_add]

private theorem concat (a b : Nat) (f : Nat → Nat) :
    total (a+b) f = total a f + total b (fun i => f (a+i)) := by
  induction b with
  | zero => rfl
  | succ b ih => rw [← Nat.add_assoc, total, ih, total, Nat.add_assoc]

private theorem pairs (n : Nat) (f : Nat → Nat) :
    total (2*n) f = total n (fun i => f (2*i) + f (2*i+1)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Nat.mul_succ, total, total, ih, total]
    omega

private theorem rotate (n a : Nat) (f : Nat → Nat) :
    total n (fun i => f ((a+i)%n)) = total n f := by
  induction a with
  | zero =>
    apply same
    intro i hi
    rw [Nat.zero_add, Nat.mod_eq_of_lt hi]
  | succ a ih =>
    have h := concat 1 n (fun i => f ((a+i)%n))
    rw [Nat.add_comm 1 n, total, ih, total, total] at h
    simp only [Nat.add_mod_right, Nat.zero_add, Nat.add_zero] at h
    simp only [Nat.add_assoc] at h ⊢
    omega

def node (n i z : Nat) := (2*i+z)%n

private theorem twice (h : Nat) (f : Nat → Nat) :
    total (2*h) (fun i => f (node (2*h) i 0) + f (node (2*h) i 1)) =
      2 * total (2*h) f := by
  simp only [node, Nat.add_zero]
  rw [← pairs (2*h) (fun j => f (j%(2*h))), Nat.two_mul (2*h), concat]
  have a := rotate (2*h) 0 f
  simp only [Nat.zero_add] at a
  rw [a, rotate, Nat.two_mul (total (2*h) f)]

def diff (x y : Nat) : Nat := if x = y then 0 else 1

private theorem tri (x y z : Nat) : diff x z ≤ diff x y + diff y z := by
  unfold diff
  split <;> split <;> split <;> omega

def shuffle (h i : Nat) := 2 * (i % h) + i / h

def splitCount (n : Nat) (A B p : Nat → Nat) :=
  total n (fun i => diff (A i) (B (p i)))

def bill (h : Nat) (A B : Nat → Nat) :=
  splitCount (2*h) A B id + splitCount (2*h) A B (shuffle h) +
    total h (fun i => diff (A (2*i)) (A (2*i+1)))

def cost (n : Nat) (A : Nat → Nat) (i : Nat) :=
  diff (A i) (A (node n i 0)) + diff (A i) (A (node n i 1))

private theorem exchange (h : Nat) (A B : Nat → Nat) :
    total (2*h) (cost (2*h) A) ≤ 2 * bill h A B := by
  unfold bill splitCount
  rw [pairs (n:=h) (f:=fun i => diff (A i) (B (id i)))]
  rw [Nat.two_mul h, concat h h, concat h h (fun i => diff (A i) (B (shuffle h i)))]
  rw [← plus, ← plus, ← plus, ← plus, ← scale]
  apply bound
  intro i hi
  have hp : 0 < h := by omega
  simp only [cost, node, shuffle, id_eq, Nat.add_zero, Nat.add_div_left _ hp,
    Nat.div_eq_of_lt hi, Nat.add_mod_left, Nat.mod_eq_of_lt hi]
  rw [Nat.mul_add, Nat.two_mul h,
      Nat.add_mod_left, Nat.add_assoc (h+h) (2*i) 1, Nat.add_mod_left,
      Nat.mod_eq_of_lt (show 2*i < h+h by omega),
      Nat.mod_eq_of_lt (show 2*i+1 < h+h by omega), Nat.zero_add]
  have left := tri (A i) (B (2*i)) (A (2*i))
  have left' := tri (A i) (A (2*i)) (A (2*i+1))
  have right := tri (A (h+i)) (B (2*i+1)) (A (2*i+1))
  have right' := tri (A (h+i)) (A (2*i+1)) (A (2*i))
  have flip (x y : Nat) : diff x y = diff y x := by simp [diff, eq_comm]
  rw [flip (B (2*i))] at left
  rw [flip (B (2*i+1))] at right
  rw [flip (A (2*i+1))] at right'
  omega

def apart (n : Nat) (A : Nat → Nat) (d i : Nat) :=
  total (2^d) (fun u => diff (A i) (A ((2^d*i+u)%n)))

private theorem branch (n : Nat) (A : Nat → Nat) (i d : Nat) :
    apart n A (d+1) i ≤ 2^d * cost n A i +
      (apart n A d (node n i 0) + apart n A d (node n i 1)) := by
  have aux (z : Nat) :
      total (2^d) (fun u => diff (A i) (A ((2^d * (2*i+z) + u)%n))) ≤
      2^d * diff (A i) (A (node n i z)) + apart n A d (node n i z) := by
    unfold apart
    rw [← fixed (2^d) (diff (A i) (A (node n i z))), ← plus]
    apply bound
    intro u _
    have eq : (2^d * node n i z + u)%n = (2^d * (2*i+z) + u)%n := by
      unfold node
      rw [← Nat.mod_add_mod, Nat.mul_mod_mod, Nat.mod_add_mod]
    rw [eq]
    exact tri _ _ _
  have step := Nat.add_le_add (aux 0) (aux 1)
  have eq : ∀ u : Nat, 2^d * (2*i+1)+u = 2^(d+1)*i+(2^d+u) := by
    intro u
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.pow_succ, Nat.add_assoc]
  simp only [eq, Nat.add_zero, ← Nat.mul_assoc, ← Nat.pow_succ] at step
  have eq' : apart n A (d+1) i =
      total (2^d + 2^d) (fun u => diff (A i) (A ((2^(d+1)*i+u)%n))) := by
    unfold apart
    rw [Nat.pow_succ, Nat.mul_two]
  rw [eq', concat, cost, Nat.mul_add]
  exact Nat.le_trans step (Nat.le_of_eq (by ac_rfl))

private theorem allRoutes (h : Nat) (A B : Nat → Nat) (d : Nat) :
    total (2*h) (apart (2*h) A d) ≤ 2^d * d * bill h A B := by
  induction d with
  | zero =>
    have eq : total (2*h) (apart (2*h) A 0) = total (2*h) (fun _ => 0) := by
      apply same
      intro i hi
      simp [apart, total, Nat.mod_eq_of_lt hi, diff]
    rw [eq, fixed]
    simp
  | succ d ih =>
    have s := bound (2*h) (fun i _ => branch (2*h) A i d)
    rw [plus, plus, scale, ← plus, twice] at s
    apply Nat.le_trans s
    apply Nat.le_trans (Nat.add_le_add
        (Nat.mul_le_mul_left _ (exchange h A B)) (Nat.mul_le_mul_left _ ih))
    rw [Nat.pow_succ, Nat.mul_succ, Nat.add_mul]
    exact Nat.le_of_eq (by ac_rfl)

/-- The labels in each data word can depend on all the input. The only
    size condition concerns labels on the first word. The number of indices
    is 2*h, and the number of routing steps is d. -/
theorem congestion {h d : Nat} (A B : Nat → Nat)
    (pos : 0 < h) (lo : 2*h ≤ 2^d) (hi : 2^d ≤ 2*(2*h))
    (light : ∀ i, i < 2*h → h ≤ total (2*h) (fun j => diff (A i) (A j))) :
    2*h ≤ 4*d*bill h A B := by
  have lb : 2*h*h ≤ total (2*h) (apart (2*h) A d) := by
    rw [← fixed]
    apply bound
    intro i small
    apply Nat.le_trans (light i small)
    rw [← rotate (2*h) (2^d*i)]
    unfold apart
    obtain ⟨j, hj⟩ := Nat.le.dest lo
    conv => rhs; arg 1; rw [← hj]
    rw [concat]
    exact Nat.le_add_right _ _
  have ub := Nat.le_trans (allRoutes h A B d)
    (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right d hi))
  have aux : 2*h*h ≤ 2*h*(2*d*bill h A B) := by
    apply Nat.le_trans (Nat.le_trans lb ub)
    exact Nat.le_of_eq (by ac_rfl)
  have single := Nat.le_of_mul_le_mul_left aux (by omega)
  apply Nat.le_trans (Nat.mul_le_mul_left 2 single)
  simp only [← Nat.mul_assoc]
  exact Nat.le_refl _

#print axioms congestion
end LastBit
