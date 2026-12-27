import Std

namespace FirstSelection
variable {A : Type}

-- A common denominator expands the finite law to a list of histories.
-- A schedule fixes first selection times. At step i, pay the number of
-- labels first selected there, requiring the current block ordinary.
abbrev Plan (A : Type) := List (Nat × (A → Bool))

def keep (xs : List A) : Plan A → List A
  | [] => xs
  | (_,test) :: rest => keep (xs.filter test) rest

def price (p : Plan A) := (p.map Prod.fst).sum

-- This is a bound conditioned only on requirements through the previous
-- step. In particular no condition on future block or avoidance tests.
def Local (q : Nat) (xs : List A) : Plan A → Prop
  | [] => True
  | (n,test) :: rest =>
      (xs.filter test).length * q^n ≤ xs.length ∧ Local q (xs.filter test) rest

theorem product (q : Nat) (p : Plan A) (xs : List A) (h : Local q xs p) :
    (keep xs p).length * q^(price p) ≤ xs.length := by
  induction p generalizing xs with
  | nil => simp [keep,price]
  | cons job rest ih =>
    obtain ⟨n,test⟩ := job
    obtain ⟨first,later⟩ := h
    have a := Nat.mul_le_mul_right (q^n) (ih _ later)
    rw [keep]
    rw [show price ((n,test)::rest) = price rest + n by
      simp [price,Nat.add_comm], Nat.pow_add, ← Nat.mul_assoc]
    exact Nat.le_trans a first

def passes (v : A) : Plan A → Bool
  | [] => true
  | (_,test) :: rest => test v && passes v rest

theorem allRows (xs : List A) : xs.filter (fun _ => true) = xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [ih]

theorem noRows (xs : List A) : xs.filter (fun _ => false) = [] := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [ih]

theorem filtering (xs : List A) (p : Plan A) :
    keep xs p = xs.filter (fun v => passes v p) := by
  induction p generalizing xs with
  | nil => simp [keep,passes,allRows]
  | cons job rest ih =>
    obtain ⟨n,test⟩ := job
    simp only [keep,ih,List.filter_filter,passes, Bool.and_comm]

theorem union (xs : List A) (hit f g : A → Bool)
    (cov : ∀ x, hit x → f x ∨ g x) :
    (xs.filter hit).length ≤ (xs.filter f).length + (xs.filter g).length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := cov x
    cases h : hit x <;> cases i : f x <;> cases j : g x <;>
      simp [List.filter_cons, h, i, j] at hx ⊢ <;> omega

theorem addPlans (q r : Nat) (xs : List A) (plans : List (Plan A))
    (ok : ∀ p ∈ plans, Local q xs p ∧ price p = r) :
    (xs.filter (fun v => plans.any (passes v))).length * q^r ≤ plans.length * xs.length := by
  induction plans with
  | nil => simp [noRows]
  | cons p ps ih =>
    have hp := ok p (.head _)
    have a := product q p xs hp.1
    rw [hp.2, filtering] at a
    have b := ih (fun h hh => ok h (List.mem_cons_of_mem _ hh))
    have c := union xs (fun v => (p::ps).any (passes v))
      (fun v => passes v p) (fun v => ps.any (passes v)) (by simp)
    have e := Nat.mul_le_mul_right (q^r) c
    rw [Nat.add_mul] at e
    rw [List.length_cons, Nat.succ_mul]
    omega

-- hit means survival AND the prescribed set occurs. Surviving histories
-- constitute at least half the starting mass. The final factor of two is
-- paid once rather than at every first-selection step.
theorem joint (q r T n : Nat) (xs : List A) (plans : List (Plan A))
    (enough : xs.length ≤ 2*n) (count : plans.length ≤ T^r)
    (ok : ∀ p ∈ plans, Local q xs p ∧ price p = r)
    (hit : A → Bool) (covered : ∀ x, hit x → ∃ p ∈ plans, passes x p) :
    (xs.filter hit).length * q^r ≤ T^r * (2*n) := by
  have c := union xs hit (fun v => plans.any (passes v)) (fun _ => false)
    (fun x hx => .inl (List.any_eq_true.mpr (covered x hx)))
  rw [noRows, List.length_nil, Nat.add_zero] at c
  exact Nat.le_trans (Nat.mul_le_mul_right (q^r) c)
    (Nat.le_trans (addPlans q r xs plans ok) (Nat.mul_le_mul count enough))

#print axioms product
#print axioms joint
end FirstSelection
