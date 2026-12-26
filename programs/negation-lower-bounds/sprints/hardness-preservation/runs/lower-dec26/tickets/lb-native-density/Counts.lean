import Std

namespace Star

def centers (v : Nat) := v / 4
def panels (v h : Nat) := v / (12 * h)
def target (v : Nat) := (v + 1) / 2
def rows (v n q : Nat) := min (v / 12) (n / (96 * 2^q))

/-- Reserve one part for selectors, h for rows, and all other places for
fillers. The number of leaves per panel is at most 3*h. -/
theorem room {v h e : Nat} (hh : 0 < h) (fit : 12*h ≤ v) (sparse : e ≤ 3*h) :
    h+1 ≤ target v ∧
    centers v + panels v h * e + (target v - (h+1)) ≤ v := by
  have leaf : panels v h * e * 4 ≤ v := by
    rw [Nat.mul_assoc]
    exact Nat.le_trans (Nat.mul_le_mul_left _ (show e * 4 ≤ 12*h by omega))
      (Nat.div_mul_le_self v (12*h))
  unfold centers target
  omega

theorem capacity {v n h : Nat} (tri : 2*n = v*(v-1))
    (hh : 0 < h) (fit : 12*h ≤ v) :
    n ≤ 96*h * (centers v * panels v h) := by
  have ha : v ≤ 8 * centers v := by unfold centers; omega
  have t : v ≤ 2 * ((12*h) * panels v h) := by
    have pos : 0 < 12*h := by omega
    have ht : 1 ≤ panels v h := Nat.div_pos fit pos
    have lo : 12*h ≤ (12*h) * panels v h := by
      simpa only [Nat.mul_one] using Nat.mul_le_mul_left (12*h) ht
    have split : 12*h * panels v h + v % (12*h) = v := Nat.div_add_mod v (12*h)
    have rem := Nat.mod_lt v pos
    omega
  have sq := Nat.mul_le_mul ha t
  have eq : 8 * centers v * (2 * (12*h * panels v h)) =
      2 * (96*h * (centers v * panels v h)) := by
    rw [show 96 = 8 * 12 by decide]
    ac_rfl
  rw [eq] at sq
  have upper : 2*n ≤ v*v := by rw [tri]; exact Nat.mul_le_mul_left _ (Nat.sub_le v 1)
  omega

theorem copies {v n q : Nat} (tri : 2*n = v*(v-1)) (pos : 0 < rows v n q) :
    12 * rows v n q ≤ v ∧ 2^q ≤ centers v * panels v (rows v n q) := by
  have fit : 12 * rows v n q ≤ v := Nat.le_trans
    (Nat.mul_le_mul_left 12 (Nat.min_le_left _ _)) (Nat.mul_div_le v 12)
  have many : rows v n q * (96 * 2^q) ≤ n :=
    (Nat.le_div_iff_mul_le (Nat.mul_pos (by decide) (Nat.two_pow_pos q))).mp
      (Nat.min_le_right _ _)
  rw [show rows v n q * (96 * 2^q) = 96 * rows v n q * 2^q by ac_rfl] at many
  exact ⟨fit, Nat.le_of_mul_le_mul_left (Nat.le_trans many (capacity tri pos fit))
    (Nat.mul_pos (by decide) pos)⟩

#print axioms room
#print axioms capacity
#print axioms copies
end Star
