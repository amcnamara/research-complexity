import Std.Tactic

/-!
A finite, denominator-cleared version of the weighted prefix transfer.
Use lists with multiplicity for a rational sample, and nonnegative integer
weights after applying one common scaling factor to all donors.
-/
namespace Mix
variable {α β : Type}

def total (xs : List α) (f : α → Nat) := (xs.map f).sum

theorem add (xs : List α) (f g : α → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp only [total,List.map_cons,List.sum_cons] at *; omega

theorem mul (xs : List α) (c : Nat) (f : α → Nat) :
    total xs (fun x => c * f x) = c * total xs f := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    simp only [total,List.map_cons,List.sum_cons] at *
    rw [ih,Nat.mul_add]

theorem const (xs : List α) (c : Nat) :
    total xs (fun _ => c) = xs.length * c := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    simp only [total,List.map_cons,List.sum_cons,List.length_cons] at *
    rw [ih,Nat.succ_mul,Nat.add_comm]

theorem mono (xs : List α) (f g : α → Nat) (h : ∀ x ∈ xs, f x ≤ g x) :
    total xs f ≤ total xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    exact Nat.add_le_add (h x (by simp)) (ih (fun y hy => h y (List.mem_cons_of_mem x hy)))

theorem swap (xs : List α) (ys : List β) (f : α → β → Nat) :
    total xs (fun x => total ys (f x)) = total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil =>
    change 0 = total ys (fun _ => 0)
    rw [const,Nat.mul_zero]
  | cons x xs ih =>
    change total ys (f x) + total xs _ =
      total ys (fun y => f x y + total xs (fun u => f u y))
    rw [ih,add]

theorem choose (xs : List α) (f : α → Nat) (c : Nat)
    (ne : xs ≠ []) (bound : total xs f ≤ xs.length * c) : ∃ x ∈ xs, f x ≤ c := by
  apply Classical.byContradiction
  intro neg
  have le := mono xs (fun _ => c+1) f (fun x hx =>
    Nat.lt_of_not_ge fun gt => neg ⟨x,hx,gt⟩)
  rw [const,Nat.mul_succ] at le
  have pos : 0 < xs.length := by cases xs <;> simp_all
  omega

variable {Ω X : Type}

def mass (xs : List X) (w : X → Ω → Nat) (o : Ω) := total xs (fun x => w x o)

/-- Donor weights have mean C. -/
theorem first (os : List Ω) (xs : List X) (w : X → Ω → Nat) (C : Nat)
    (unit : ∀ x ∈ xs, total os (w x) = os.length*C) :
    total os (mass xs w) = os.length * (xs.length*C) := by
  unfold mass
  rw [← swap xs os w]
  have h : total xs (fun x => total os (w x)) = total xs (fun _ => os.length*C) :=
    Nat.le_antisymm (mono _ _ _ (fun x hx => Nat.le_of_eq (unit x hx)))
      (mono _ _ _ (fun x hx => Nat.le_of_eq (unit x hx).symm))
  rw [h,const]
  ac_rfl

theorem expand (xs : List X) (f : X → Nat) :
    total xs f ^ 2 = total xs (fun x => total xs (fun y => f x * f y)) := by
  rw [Nat.pow_two]
  conv => rhs; arg 2; ext x; rw [mul]
  conv => rhs; arg 2; ext x; rw [Nat.mul_comm]
  rw [mul]

/-- The penalty may be zero on pairs with disjoint additional exposed sets. -/
theorem second (os : List Ω) (xs : List X) (w : X → Ω → Nat) (C : Nat)
    (penalty : X → X → Nat)
    (pair : ∀ x ∈ xs, ∀ y ∈ xs, total os (fun o => w x o * w y o) ≤
      os.length*C^2 + penalty x y) :
    total os (fun o => mass xs w o ^ 2) ≤
      os.length * (xs.length*C)^2 + total xs (fun x => total xs (penalty x)) := by
  unfold mass
  conv => lhs; arg 2; ext o; rw [expand]
  rw [swap os xs (fun o x => total xs (fun y => w x o * w y o))]
  have step : ∀ x ∈ xs, total os (fun o => total xs (fun y => w x o * w y o)) ≤
      xs.length * (os.length*C^2) + total xs (penalty x) := by
    intro x hx
    rw [swap os xs (fun o y => w x o * w y o),← const xs,← add]
    exact mono _ _ _ (pair x hx)
  refine Nat.le_trans (mono _ _ _ step) ?_
  rw [add,const,Nat.pow_two,Nat.pow_two]
  exact Nat.le_of_eq (by ac_rfl)

/-- Two cases of the squared deviation identity, with cut-off subtraction. -/
theorem quad (u v : Nat) (lt : u ≤ v) :
    2*v*u + (v-u)^2 = v^2 + u^2 := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le lt
  rw [Nat.add_sub_cancel_left,Nat.pow_two,Nat.pow_two,Nat.pow_two,
    Nat.mul_assoc,Nat.add_mul,Nat.add_mul,Nat.mul_add,Nat.mul_add,Nat.mul_add d,Nat.mul_comm d u]
  omega

def low (q z : Nat) := if z < q then 1 else 0

theorem point (q d z : Nat) :
    2*(q+d)*z + d^2 * low q z ≤ (q+d)^2 + z^2 := by
  unfold low
  by_cases h : z ≤ q+d
  · rw [← quad z (q+d) h]
    split
    · rw [Nat.mul_one]
      exact Nat.add_le_add_left (Nat.pow_le_pow_left (by omega) _) _
    · rw [Nat.mul_zero]; omega
  · have p := quad (q+d) z (by omega)
    rw [Nat.mul_right_comm,if_neg (by omega),Nat.mul_zero]
    omega

theorem tail (os : List Ω) (z : Ω → Nat) (q d V : Nat)
    (mean : total os z = os.length*(q+d))
    (moment : total os (fun o => (z o)^2) ≤ os.length*(q+d)^2 + V) :
    d^2 * total os (fun o => low q (z o)) ≤ V := by
  have h := mono os _ _ (fun o _ => point q d (z o))
  rw [add,add,mul,mul,mean,const] at h
  have eq : 2*(q+d)*(os.length*(q+d)) = 2*(os.length*(q+d)^2) := by
    rw [Nat.pow_two]
    ac_rfl
  rw [eq] at h
  omega

/-- Choose x before measuring the failure frequency. A(o) is donor mass
    lost regardless of x. Collision loss U(o,x) is charged separately.
    F(x,o) is 1 for failure and 0 for success. -/
theorem recipient (os : List Ω) (xs : List X) (z A : Ω → Nat)
    (U : Ω → X → Nat) (F : X → Ω → Nat) (q d V C : Nat)
    (ne : xs ≠ []) (mean : total os z = os.length*(q+d))
    (moment : total os (fun o => (z o)^2) ≤ os.length*(q+d)^2 + V)
    (collision : total os (fun o => total xs (U o)) ≤ xs.length * C)
    (fails : ∀ x ∈ xs, ∀ o ∈ os, F x o = 0 ∨
      (F x o = 1 ∧ z o ≤ A o + U o x)) :
    ∃ x ∈ xs, d^2 * (q * total os (F x)) ≤ q*V + d^2 * (total os A + C) := by
  rw [swap] at collision
  obtain ⟨x,hx,small⟩ := choose _ _ _ ne collision
  have each : ∀ o ∈ os, q * F x o ≤ q * low q (z o) + (A o + U o x) := by
    intro o ho
    rcases fails x hx o ho with e | ⟨e,loss⟩
    · rw [e,Nat.mul_zero]
      exact Nat.zero_le _
    rw [e,Nat.mul_one]
    unfold low
    split <;> simp only [Nat.mul_one,Nat.mul_zero] <;> omega
  have h := mono os _ _ each
  rw [add,mul,mul,add] at h
  have a := Nat.mul_le_mul_left (d^2) (Nat.le_trans h
    (Nat.add_le_add_left (Nat.add_le_add_left small _) _))
  rw [Nat.mul_add (d^2), Nat.mul_left_comm (d^2) q (total os (fun o => low q (z o)))] at a
  refine ⟨x,hx,Nat.le_trans a ?_⟩
  exact Nat.add_le_add_right (Nat.mul_le_mul_left q (tail os z q d V mean moment)) _

#print axioms first
#print axioms second
#print axioms recipient
end Mix
