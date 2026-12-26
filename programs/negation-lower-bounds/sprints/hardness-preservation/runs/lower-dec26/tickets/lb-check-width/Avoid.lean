import Std

/-!
A first-moment test for nested multislices. Lists model finite rational
laws by repetitions. A column is a mask, a row is a conditioned positive.
The columns in 'conditional' are restricted to masks avoiding a fixed A.
-/
namespace WidthCheck

variable {Y J : Type}

def mass (ys : List Y) (f : Y → Nat) := (ys.map f).sum
def ind (p : Bool) : Nat := if p then 1 else 0

private theorem leMass (ys : List Y) {f g : Y → Nat}
    (h : ∀ y, f y ≤ g y) : mass ys f ≤ mass ys g := by
  induction ys with
  | nil => exact Nat.le_refl _
  | cons y ys ih => exact Nat.add_le_add (h y) ih

private theorem plus (ys : List Y) (f g : Y → Nat) :
    mass ys (fun y => f y + g y) = mass ys f + mass ys g := by
  induction ys with
  | nil => rfl
  | cons y ys ih =>
    simp only [mass, List.map_cons, List.sum_cons] at *
    omega

private theorem mul (ys : List Y) (a : Nat) (f : Y → Nat) :
    mass ys (fun y => a * f y) = a * mass ys f := by
  induction ys with
  | nil => simp [mass]
  | cons y ys ih =>
    simp only [mass, List.map_cons, List.sum_cons, Nat.mul_add] at *
    rw [ih]

private theorem const (ys : List Y) (a : Nat) :
    mass ys (fun _ => a) = a * ys.length := by
  induction ys with
  | nil => simp [mass]
  | cons y ys ih =>
    simp only [mass, List.map_cons, List.sum_cons, List.length_cons, Nat.mul_succ] at *
    omega

private theorem swap (ys : List Y) (js : List J) (f : Y → J → Nat) :
    mass ys (fun y => mass js (f y)) = mass js (fun j => mass ys (fun y => f y j)) := by
  induction ys with
  | nil => simp [mass, List.map_const']
  | cons y ys ih =>
    change mass js (f y) + mass ys _ = mass js (fun j => f y j + mass ys (fun z => f z j))
    rw [plus, ih]

def good (ys : List Y) (hit : Y → J → Bool) (j : J) :=
  decide (ys.length ≤ 4 * mass ys (fun y => ind (hit y j)))

/-- At least 15/16 of the rows hit half of the remaining columns.
Then at least 7/24 of these columns hit a quarter of all rows.
No hypothesis on independence between entries of the matrix. -/
theorem conditional (ys : List Y) (js : List J) (far : Y → Bool) (hit : Y → J → Bool)
    (pos : 0 < ys.length)
    (outside : 15 * ys.length ≤ 16 * mass ys (fun y => ind (far y)))
    (row : ∀ y, far y = true → js.length ≤ 2 * mass js (fun j => ind (hit y j))) :
    7 * js.length ≤ 24 * mass js (fun j => ind (good ys hit j)) := by
  have lo := leMass ys (f := fun y => js.length * ind (far y))
    (g := fun y => 2 * mass js (fun j => ind (hit y j))) (by
      intro y
      dsimp only
      cases h : far y with
      | false => simp [ind]
      | true => simpa [ind] using row y h)
  rw [mul, mul, swap ys js (fun y j => ind (hit y j))] at lo
  have hi := leMass js (f := fun j => 4 * mass ys (fun y => ind (hit y j)))
    (g := fun j => ys.length + (3*ys.length)*ind (good ys hit j)) (by
      intro j
      have cap := leMass ys (f := fun y => ind (hit y j)) (g := fun _ => 1)
        (by intro y; simp [ind]; split <;> decide)
      rw [const, Nat.one_mul] at cap
      dsimp only
      by_cases h : ys.length ≤ 4 * mass ys (fun y => ind (hit y j))
      · rw [show good ys hit j = true from decide_eq_true h, show ind true = 1 by rfl, Nat.mul_one]
        omega
      · rw [show good ys hit j = false from decide_eq_false h, show ind false = 0 by rfl, Nat.mul_zero]
        omega)
  rw [mul, plus, const, mul, Nat.mul_assoc 3] at hi
  have many := Nat.mul_le_mul_left js.length outside
  rw [Nat.mul_left_comm _ 15, Nat.mul_left_comm _ 16, Nat.mul_comm js.length ys.length] at many
  apply Nat.le_of_mul_le_mul_left _ pos
  rw [Nat.mul_left_comm _ 7, Nat.mul_left_comm _ 24]
  omega

/-- A short certificate or a large bill accounts for every row with too few
outside positions. For the large-threshold branch use no short certificates
and charge the overlap with the rejected pattern. -/
theorem outsideRows (ys : List Y) (far short : Y → Bool) (cost : Y → Nat)
    (limit : Nat) (pos : 0 < limit)
    (rare : 32 * mass ys (fun y => ind (short y)) ≤ ys.length)
    (cheap : 32 * mass ys cost ≤ limit * ys.length)
    (cover : ∀ y, far y = false → short y = true ∨ limit ≤ cost y) :
    15 * ys.length ≤ 16 * mass ys (fun y => ind (far y)) := by
  have h := leMass ys (f := fun _ => limit)
    (g := fun y => limit * ind (far y) + limit * ind (short y) + cost y) (by
      intro y
      dsimp only
      cases e : far y with
      | true => simp [ind, Nat.le_add_right, Nat.le_add_left]; omega
      | false =>
        rcases cover y e with good | large
        · simp [ind, good]
        · simp only [ind, Bool.false_eq_true, ↓reduceIte, Nat.mul_zero]
          omega)
  rw [const, plus, plus, mul, mul] at h
  have r := Nat.mul_le_mul_left limit rare
  rw [Nat.mul_left_comm limit 32] at r
  apply Nat.le_of_mul_le_mul_left _ pos
  rw [Nat.mul_left_comm limit 15, Nat.mul_left_comm limit 16]
  omega

private theorem powers (a n : Nat) :
    a^n * a + n * a^n ≤ (a+1)^n * a ∧
    (a+1)^n * (a+1) ≤ a^n * (a+1) + n * (a+1)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h₁ := Nat.mul_le_mul_right (a+1) ih.1
    have h₂ := Nat.mul_le_mul_right a ih.2
    have h₃ := Nat.mul_le_mul_left n (Nat.mul_le_mul_left ((a+1)^n) (Nat.le_succ a))
    simp only [Nat.pow_succ, Nat.mul_succ, Nat.succ_mul, Nat.mul_add, Nat.add_mul,
      Nat.mul_assoc] at *
    constructor <;> omega

/-- With independent omission probability ((2r-1)/(2r))^2 per position,
r omissions have probability between 1/4 and 1/2. -/
theorem omission (r : Nat) (hr : 0 < r) :
    ((2*r)^2)^r ≤ 4 * ((2*r-1)^2)^r ∧
    2 * ((2*r-1)^2)^r ≤ ((2*r)^2)^r := by
  let x := (2*r-1)^r
  let y := (2*r)^r
  obtain ⟨p, q⟩ := powers (2*r-1) r
  rw [show 2*r-1+1 = 2*r by omega] at p q
  have xy : x ≤ y := Nat.pow_le_pow_left (Nat.sub_le _ _) _
  change x * (2*r-1) + r*x ≤ y * (2*r-1) at p
  change y * (2*r) ≤ x * (2*r) + r*y at q
  rw [Nat.mul_sub, Nat.mul_sub, Nat.mul_one, Nat.mul_one, Nat.mul_comm r x] at p
  rw [Nat.mul_comm r y] at q
  rw [Nat.mul_left_comm x 2, Nat.mul_left_comm y 2] at p q
  have lo : y ≤ 2*x := by
    apply Nat.le_of_mul_le_mul_right _ hr
    rw [Nat.mul_assoc]
    omega
  have hi : 3*x ≤ 2*y := by
    apply Nat.le_of_mul_le_mul_right _ hr
    rw [Nat.mul_assoc, Nat.mul_assoc]
    omega
  rw [← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm 2 r, Nat.pow_mul, Nat.pow_mul, Nat.mul_comm r 2]
  change y^2 ≤ 4*x^2 ∧ 2*x^2 ≤ y^2
  have l := Nat.pow_le_pow_left lo 2
  have h := Nat.pow_le_pow_left hi 2
  rw [Nat.mul_pow] at l
  rw [Nat.mul_pow, Nat.mul_pow] at h
  rw [show 3^2 = 9 by decide, show 2^2 = 4 by decide] at h
  rw [show 2^2 = 4 by decide] at l
  omega

#print axioms outsideRows
#print axioms conditional
#print axioms omission
end WidthCheck
