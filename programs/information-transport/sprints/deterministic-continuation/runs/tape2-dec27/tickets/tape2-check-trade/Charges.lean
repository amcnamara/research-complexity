import Std

/-!
Integer bounds for duplicated read and return records. The two terms count
crossing visits before the fixed constants of the encoding. Headers, single
initial visits, and the existence of low-crossing shifts are separate.
The estimates apply to either tile width used in the review.
-/
namespace TradeCheck

/-- Floor loss in the common interval length at the maximal cap. -/
theorem interval (n Q t : Nat) (ht : 0 < t) (tq : t ≤ Q)
    (upper : n * t^2 ≤ Q^2) :
    n * t ≤ 2 * (Q * (Q / t)) := by
  have pos := Nat.div_pos tq ht
  have rem := Nat.mod_lt Q ht
  have split := Nat.div_add_mod Q t
  have extra : t ≤ t * (Q / t) := Nat.le_mul_of_pos_right t pos
  have rounded : Q ≤ 2 * (t * (Q / t)) := by omega
  apply Nat.le_of_mul_le_mul_right _ ht
  calc
    n * t * t = n * t^2 := by rw [Nat.mul_assoc, Nat.pow_two]
    _ ≤ Q^2 := upper
    _ = Q * Q := by rw [Nat.pow_two]
    _ ≤ Q * (2 * (t * (Q / t))) := Nat.mul_le_mul_left _ rounded
    _ = 2 * (Q * (Q / t)) * t := by ac_rfl

def indexSum (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k+1 => indexSum f k + f (k+1)

/-- A finite telescoping bound over padded indices. A missing index may
be charged zero. No conversion to real numbers or infinite sums. -/
theorem sumCharges (p C A : Nat) (hp : 2 ≤ p) (f : Nat → Nat)
    (localBound : ∀ i, 0 < i → (C * i)^p * f i ≤ A) (k : Nat) :
    C^p * indexSum f k ≤ 2 * A := by
  have step (i : Nat) (hi : 0 < i) :
      C^p * f i * i * (i+1) ≤ 2 * A := by
    calc
      _ ≤ C^p * f i * i * (2*i) :=
        Nat.mul_le_mul_left _ (by omega)
      _ = 2 * (C^p * i^2 * f i) := by rw [Nat.pow_two]; ac_rfl
      _ ≤ 2 * (C^p * i^p * f i) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _
          (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right hi hp)))
      _ = 2 * ((C*i)^p * f i) := by rw [Nat.mul_pow]
      _ ≤ 2 * A := Nat.mul_le_mul_left _ (localBound i hi)
  have stronger (m : Nat) :
      C^p * indexSum f m * (m+1) ≤ 2*A*m := by
    induction m with
    | zero => simp [indexSum]
    | succ m ih =>
      apply Nat.le_of_mul_le_mul_right _ (Nat.succ_pos m)
      have u := Nat.mul_le_mul_right (m+1+1) ih
      have v := step (m+1) (Nat.succ_pos m)
      calc
        _ = C^p * indexSum f m * (m+1) * (m+1+1)
              + C^p * f (m+1) * (m+1) * (m+1+1) := by
                simp only [indexSum, Nat.succ_eq_add_one, Nat.mul_add, Nat.add_mul, Nat.mul_one]
                ac_rfl
        _ ≤ 2*A*m*(m+1+1) + 2*A := Nat.add_le_add u v
        _ = 2*A*(m+1)*(m+1) := by
          simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
          ac_rfl
  apply Nat.le_of_mul_le_mul_right _ (Nat.succ_pos k)
  exact Nat.le_trans (stronger k) (Nat.mul_le_mul_left _ (Nat.le_succ k))

def copies (j W H : Nat) := j^3 * W / H
def readCharge (B n t H j W : Nat) :=
  copies j W H * n * (2 * (B*t / j^12) / W)
def laterCharge (B H i j W : Nat) :=
  copies j W H * i * (2 * (B*H / j^10) / W)

private theorem visits (j W H cap : Nat) :
    copies j W H * (2 * cap / W) * H ≤ j^3 * (2 * cap) := by
  calc
    _ = (j^3 * W / H * H) * (2 * cap / W) := by unfold copies; ac_rfl
    _ ≤ (j^3 * W) * (2 * cap / W) := Nat.mul_le_mul_right _ (Nat.div_mul_le_self _ _)
    _ = j^3 * (W * (2 * cap / W)) := by rw [Nat.mul_assoc]
    _ ≤ _ := Nat.mul_le_mul_left _ (Nat.mul_div_le _ _)

private theorem reading (B n t H j W : Nat) (h : 0 < H) (cap : n*t ≤ 2*H) :
    j^9 * readCharge B n t H j W ≤ 4*B := by
  let R := B*t / j^12
  have bound : R * j^12 ≤ B*t := Nat.div_mul_le_self _ _
  apply Nat.le_of_mul_le_mul_right _ h
  calc
    _ = (j^9 * n) * (copies j W H * (2*R / W) * H) := by
      unfold readCharge; dsimp only [R]; ac_rfl
    _ ≤ (j^9 * n) * (j^3 * (2*R)) := Nat.mul_le_mul_left _ (visits j W H R)
    _ = 2 * n * (R * j^12) := by
      rw [show j^12 = j^9 * j^3 from Nat.pow_add j 9 3]; ac_rfl
    _ ≤ 2 * n * (B*t) := Nat.mul_le_mul_left _ bound
    _ = 2 * B * (n*t) := by ac_rfl
    _ ≤ 2 * B * (2*H) := Nat.mul_le_mul_left _ cap
    _ = 4*B*H := by rw [show (4:Nat) = 2*2 by rfl]; ac_rfl

private theorem later (B H i j W : Nat) (h : 0 < H) (ij : i ≤ j) :
    j^6 * laterCharge B H i j W ≤ 2*B := by
  let D := B*H / j^10
  have bound : D * j^10 ≤ B*H := Nat.div_mul_le_self _ _
  apply Nat.le_of_mul_le_mul_right _ h
  calc
    _ = (j^6 * i) * (copies j W H * (2*D / W) * H) := by
      unfold laterCharge; dsimp only [D]; ac_rfl
    _ ≤ (j^6 * j) * (j^3 * (2*D)) :=
      Nat.mul_le_mul (Nat.mul_le_mul_left _ ij) (visits j W H D)
    _ = 2 * (D * j^10) := by
      rw [show j^10 = j^7 * j^3 from Nat.pow_add j 7 3,
          show j^7 = j^6 * j from Nat.pow_succ j 6]
      ac_rfl
    _ ≤ 2 * (B*H) := Nat.mul_le_mul_left _ bound
    _ = 2*B*H := by rw [Nat.mul_assoc]

/-- Both duplicated crossing terms survive summation with integer floors.
The family may have different widths at every index. The charges vanish
at a zero width, so this also permits omitting arbitrary indices. -/
theorem duplicated (B n Q t C : Nat) (W : Nat → Nat)
    (ht : 0 < t) (tq : t ≤ Q) (upper : n * t^2 ≤ Q^2) (hc : 0 < C) :
    let H := Q * (Q / t)
    C^9 * indexSum (fun i => readCharge B n t H (C*i) (W i)) n ≤ 8*B ∧
    C^6 * indexSum (fun i => laterCharge B H i (C*i) (W i)) n ≤ 4*B := by
  let H := Q * (Q / t)
  have h : 0 < H := Nat.mul_pos (Nat.lt_of_lt_of_le ht tq) (Nat.div_pos tq ht)
  have cap := interval n Q t ht tq upper
  constructor
  · have r := sumCharges 9 C (4*B) (by decide)
      (fun i => readCharge B n t H (C*i) (W i))
      (fun i _ => reading B n t H (C*i) (W i) h cap) n
    rw [← Nat.mul_assoc] at r
    exact r
  · have l := sumCharges 6 C (2*B) (by decide)
      (fun i => laterCharge B H i (C*i) (W i))
      (fun i _ => later B H i (C*i) (W i) h (Nat.le_mul_of_pos_left _ hc)) n
    rw [← Nat.mul_assoc] at l
    exact l

#print axioms interval
#print axioms sumCharges
#print axioms duplicated

end TradeCheck
