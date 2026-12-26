import Std

/- A component is recorded by its graphic nullity, ignoring components
   without cycles. Only the three possible changes after a pivot matter.
   The graph interpretation of those changes is a separate hand proof. -/
namespace CoreCheck

def credit : List Nat → Nat
  | [] => 0
  | k :: ks => (2*k - 1) + credit ks

inductive Pivot : List Nat → List Nat → Prop
  | last (xs) : Pivot (1 :: xs) xs
  | lower (k xs) : Pivot ((k+2) :: xs) ((k+1) :: xs)
  | split (a b xs) : Pivot ((a+b+2) :: xs) ((a+1) :: (b+1) :: xs)
  | keep (k) {xs ys} : Pivot xs ys → Pivot (k :: xs) (k :: ys)

theorem drops {xs ys : List Nat} (step : Pivot xs ys) :
    credit ys < credit xs := by
  induction step <;> simp only [credit] <;> omega

theorem cap (xs : List Nat) : credit xs ≤ 2 * xs.sum - 1 := by
  induction xs with
  | nil => simp [credit]
  | cons k xs ih =>
      simp only [credit, List.sum_cons]
      omega

inductive Trace : List Nat → Nat → List Nat → Prop
  | stop (xs) : Trace xs 0 xs
  | move {xs ys zs h} : Pivot xs ys → Trace ys h zs → Trace xs (h+1) zs

theorem budget {xs ys : List Nat} {h D : Nat} (steps : Trace xs h ys)
    (initial : xs.sum ≤ D) : h + credit ys ≤ 2 * D - 1 := by
  have pays : h + credit ys ≤ credit xs := by
    clear initial
    induction steps with
    | stop => simp
    | move step _ ih =>
        have := drops step
        omega
  have := cap xs
  omega

/-- Integer form of a one-sided Bernoulli estimate. -/
theorem loss (q k : Nat) (pos : 1 ≤ q) :
    q * q^k ≤ q * (q-1)^k + k * q^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have prev := Nat.mul_le_mul_right (q-1) ih
    have bound := Nat.mul_le_mul_left (k * q^k) (Nat.sub_le q 1)
    rw [Nat.add_mul, Nat.mul_assoc q ((q-1)^k), ← Nat.pow_succ] at prev
    have split : q * q^k * (q-1) + q * q^k = q * q^(k+1) := by
      rw [← Nat.mul_succ, show (q-1).succ = q by omega, Nat.mul_assoc, ← Nat.pow_succ]
    have bound' : k*q^k*(q-1) ≤ k*q^(k+1) := by
      rw [Nat.pow_succ, ← Nat.mul_assoc]
      exact bound
    have eq : q * q^k = q^(k+1) := by rw [Nat.pow_succ, Nat.mul_comm]
    rw [Nat.succ_mul]
    simp only [Nat.succ_eq_add_one] at prev
    omega

/-- With r=k+1 trials and q equally likely labels, q even and
    q/2 ≤ r ≤ q, at least a quarter of the label strings have
    exactly one zero. The inequality uses integer cardinalities. -/
theorem hit (b k : Nat) (lo : b ≤ k) (hi : k+1 ≤ 2*(b+1)) :
    (2*(b+1))^(k+1) ≤ 4*(k+1)*(2*(b+1)-1)^k := by
  let q := 2*(b+1)
  change q^(k+1) ≤ 4*(k+1)*(q-1)^k
  induction lo with
  | refl =>
    have h := loss q b (by omega)
    have half : q * q^b = 2 * (b * q^b) + 2 * q^b := by
      change (2 * (b+1)) * q^b = _
      rw [Nat.mul_assoc 2 (b+1), Nat.succ_mul b, Nat.mul_add 2]
    rw [Nat.pow_succ, Nat.mul_comm (q^b),
        show 4*(b+1) = 2*q by omega, Nat.mul_assoc 2 q]
    omega
  | @step k _ ih =>
    have inc : (k+1)*q ≤ (k+2)*(q-1) := by
      have eq : (k+2)*(q-1) + (k+2) = (k+1)*q + q := by
        rw [← Nat.mul_succ, show (q-1).succ = q by omega, Nat.succ_mul (k+1)]
      omega
    calc
      q^(k+1+1) = q^(k+1)*q := Nat.pow_succ q (k+1)
      _ ≤ 4*(k+1)*(q-1)^k*q := Nat.mul_le_mul_right q (ih (by omega))
      _ = 4*(q-1)^k*((k+1)*q) := by ac_rfl
      _ ≤ 4*(q-1)^k*((k+2)*(q-1)) := Nat.mul_le_mul_left _ inc
      _ = 4*(k+1+1)*(q-1)^(k+1) := by rw [Nat.pow_succ]; ac_rfl

#print axioms drops
#print axioms budget
#print axioms hit
end CoreCheck
