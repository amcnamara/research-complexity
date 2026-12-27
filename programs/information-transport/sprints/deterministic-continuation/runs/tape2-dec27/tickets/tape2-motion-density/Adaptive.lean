import Std

/- Exact integer bookkeeping in (1), (2) and (5). The tile code has
   a variable part (e.g. reading visits and exterior symbols) and a part
   bounded on every use (e.g. an interior with two low edges). -/
namespace ReadLoad

structure Tile where
  uses : Nat
  variableBits : Nat
  localBits : Nat

def price (z : Tile) := z.uses * (z.variableBits + z.localBits)

/-- A tile may supply many intervals. Only the variable part is billed
    at the full duplication bound. -/
theorem duplication (tiles : List Tile) (copies perUse : Nat)
    (h : ∀ z ∈ tiles, z.uses ≤ copies ∧ z.localBits ≤ perUse) :
    (tiles.map price).sum ≤
      copies * (tiles.map Tile.variableBits).sum + (tiles.map Tile.uses).sum * perUse := by
  induction tiles with
  | nil => simp
  | cons z zs ih =>
    have b := h z (by simp)
    have more := ih fun y hy => h y (List.mem_cons_of_mem _ hy)
    have a := Nat.mul_le_mul_right z.variableBits b.1
    have c := Nat.mul_le_mul_left z.uses b.2
    simp only [List.map_cons, List.sum_cons, price, Nat.mul_add, Nat.add_mul]
    omega

def load (p B : Nat) := 1 + p / B
def width (p B H j : Nat) := j^4 * load p B * H
def copies (p B j : Nat) := j^7 * load p B

theorem read_split {p B H j : Nat} (hB : 0 < B) :
    p * H * j^4 ≤ B * width p B H j := by
  have a : p / B < load p B := by unfold load; omega
  have b := Nat.le_of_lt ((Nat.div_lt_iff_lt_mul hB).mp a)
  have c := Nat.mul_le_mul_right (H * j^4) b
  simpa only [width, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using c

theorem copies_bound {p B j t : Nat} (hB : 0 < B)
    (stopped : p * j^12 ≤ B * t) (included : j^12 ≤ t) :
    copies p B j * j^5 ≤ 2 * t := by
  have hp := Nat.le_trans (Nat.mul_le_mul_right (j^12) (Nat.mul_div_le p B)) stopped
  rw [Nat.mul_assoc] at hp
  have small := Nat.le_of_mul_le_mul_left hp hB
  unfold copies load
  rw [Nat.mul_right_comm, ← Nat.pow_add, show 7 + 5 = 12 from rfl, Nat.mul_add, Nat.mul_one,
      Nat.mul_comm _ (p / B)]
  omega

/-- The same bound on crossed edges works even when a full read would
    take arbitrarily long. Here p is the observed part of that read. -/
theorem visit_price {p B j H n t : Nat}
    (stopped : p * j^12 ≤ B * t) (schedule : n * t ≤ 2 * H) :
    copies p B j * n * p * j^9 ≤ 2 * B * width p B H j := by
  have first := Nat.mul_le_mul_left n stopped
  have second := Nat.mul_le_mul_left B schedule
  rw [Nat.mul_left_comm n B] at first
  have both := Nat.mul_le_mul_right (j^4 * load p B) (Nat.le_trans first second)
  unfold copies width
  have merge : j^7 * j^9 = j^12 * j^4 := by rw [← Nat.pow_add, ← Nat.pow_add]
  calc
    _ = n * (p * (j^7 * j^9)) * load p B := by ac_rfl
    _ = n * (p * j^12) * (j^4 * load p B) := by rw [merge]; ac_rfl
    _ ≤ B * (2 * H) * (j^4 * load p B) := both
    _ = _ := by ac_rfl

/-- r is rounded up. The input inequality allows the factor two lost
    in this rounding when the unrounded quantity is at least one. -/
theorem sparse_price {p B j r ell bits : Nat}
    (rounded : r * (j^14 * load p B * ell) ≤ 2 * B) :
    copies p B j * (r * bits) * (j^7 * ell) ≤ 2 * B * bits := by
  calc
    _ = r * ((j^7 * j^7) * load p B * ell) * bits := by unfold copies; ac_rfl
    _ ≤ _ := by rw [← Nat.pow_add]; exact Nat.mul_le_mul_right bits rounded

#print axioms duplication
#print axioms read_split
#print axioms copies_bound
#print axioms visit_price
#print axioms sparse_price
end ReadLoad
