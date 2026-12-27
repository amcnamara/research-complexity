import Std

/- One common reference path. Each group may use donors from paths with
   different records outside the group. All logarithms are eliminated. -/
namespace ManyOrders

structure Group where
  patterns : Nat
  bits : Nat

def volume : List Group → Nat
  | [] => 1
  | a :: rs => a.patterns * volume rs
def price (rs : List Group) : Nat := (rs.map Group.bits).sum

/-- Multiply pattern counts, even for mutually dependent input projections. -/
theorem product_charge {h t : Nat} (rs : List Group)
    (ok : ∀ r ∈ rs, 2 ^ h ≤ r.patterns * 2 ^ (r.bits + t)) :
    2 ^ (rs.length * h) ≤ volume rs * 2 ^ (price rs + rs.length * t) := by
  induction rs with
  | nil => simp [volume, price]
  | cons a rs ih =>
    have step := Nat.mul_le_mul (ok a List.mem_cons_self)
      (ih fun b hb => ok b (List.mem_cons_of_mem a hb))
    simp only [volume, price, List.map_cons, List.sum_cons,
      List.length_cons, Nat.succ_mul] at step ⊢
    rw [Nat.add_comm (rs.length * h), Nat.pow_add]
    apply Nat.le_trans step
    have split : a.bits + (rs.map Group.bits).sum + (rs.length * t + t) =
        (a.bits + t) + ((rs.map Group.bits).sum + rs.length * t) := by omega
    rw [split]
    simp only [Nat.pow_add]
    exact Nat.le_of_eq (by ac_rfl)

/-- Equation (6). Inputs include the actual reference product bound, a
    marginal lower bound per group and separate visit and snapshot prices. -/
theorem motion (rs : List Group) (B K C W T Z F g h t : Nat)
    (cover : B ≤ C + K * (rs.length + 1))
    (move : W * C ≤ T)
    (catalogue : volume rs ≤ 2 ^ Z)
    (ok : ∀ r ∈ rs, 2 ^ h ≤ r.patterns * 2 ^ (r.bits + t))
    (encode : price rs ≤ F * (C + rs.length + 1) + 2 * g * W * rs.length)
    (small : 2 * (F + 2 * g * W + t) ≤ h) :
    W * (B * h) ≤ W * (K * (h + 2 * Z + 2 * F)) + (h + 2 * K * F) * T := by
  have exp := Nat.le_trans (product_charge rs ok) (Nat.mul_le_mul_right _ catalogue)
  rw [← Nat.pow_add] at exp
  have bits : rs.length * h ≤ Z + (price rs + rs.length * t) := by
    apply Nat.le_of_not_lt
    intro bad
    exact (Nat.not_lt_of_ge exp)
      (Nat.pow_lt_pow_of_lt (by decide : 1 < 2) bad)
  have absorb := Nat.mul_le_mul_right rs.length small
  simp only [Nat.mul_add, Nat.add_mul] at absorb encode
  rw [Nat.mul_comm h rs.length] at absorb
  rw [Nat.mul_comm rs.length t] at bits
  have bound : rs.length * h ≤ 2 * Z + 2 * F * (C + 1) := by
    simp only [Nat.mul_add, Nat.mul_one]
    simp only [Nat.mul_assoc, Nat.mul_one] at absorb encode ⊢
    omega
  have mid : B * h ≤ K * (h + 2 * Z + 2 * F) + (h + 2 * K * F) * C := by
    calc
      _ ≤ (C + K * (rs.length + 1)) * h := Nat.mul_le_mul_right h cover
      _ = C * h + K * (rs.length * h + h) := by rw [Nat.add_mul, Nat.mul_assoc, Nat.add_mul, Nat.one_mul]
      _ ≤ C * h + K * ((2 * Z + 2 * F * (C + 1)) + h) :=
        Nat.add_le_add_left (Nat.mul_le_mul_left K (Nat.add_le_add_right bound h)) _
      _ = _ := by
        simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
        ac_rfl
  apply Nat.le_trans (Nat.mul_le_mul_left W mid)
  rw [Nat.mul_add, Nat.mul_left_comm W (h + 2 * K * F)]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left _ move) _

#print axioms product_charge
#print axioms motion
end ManyOrders
