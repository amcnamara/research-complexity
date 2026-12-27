import Std

/- Per-digit movement of a triangular quotient, including truncation to any
   consecutive input interval. Each payment counts both ends of a walk. -/
namespace PrefixEarly

def walk (x y : Nat) := (x - y) + (y - x) + 1

/-- The highest changing digit can change the output block by at most one.
    Lower digits select arbitrary offsets into the two blocks. -/
theorem near (r i j x y : Nat) (ij : i ≤ j + 1) (ji : j ≤ i + 1)
    (hx : x < r) (hy : y < r) :
    walk (i*r+x) (j*r+y) ≤ 2*r := by
  have f := Nat.mul_le_mul_right r ij
  have g := Nat.mul_le_mul_right r ji
  simp only [Nat.add_mul, Nat.one_mul] at f g
  unfold walk
  omega

def bill (pay : Nat → Nat) (s : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => bill pay s n + pay (s+n)

private theorem carry (x h : Nat) (pos : 0 < h) :
    ((x+1)%h = 0 ∧ x%h+1 = h) ∨ (x+1)%h = x%h+1 := by
  have a := Nat.mod_lt x pos
  have e : (x+1)%h = (x%h + 1)%h := by
    exact (Nat.add_mod x 1 h).trans (by rw [Nat.add_mod (x%h) 1 h, Nat.mod_mod])
  by_cases z : x%h + 1 = h
  · left
    exact ⟨by rw [e, z, Nat.mod_self], z⟩
  · right
    exact e.trans (Nat.mod_eq_of_lt (by omega))

/-- If each paid jump in one digit has distance including endpoints at most
    2*r, and a carry into it requires clearing a suffix of d*r input values,
    then the interval's bill times d is at most 2*n plus one endpoint term. -/
theorem discounted (r d : Nat) (hr : 0 < r) (hd : 0 < d)
    (pay : Nat → Nat) (rare : ∀ x, pay x ≠ 0 → (x+1)%(d*r) = 0)
    (short : ∀ x, pay x ≤ 2*r) (s n : Nat) :
    d * bill pay s n ≤ 2*n + 2*(d*r) := by
  have pos := Nat.mul_pos hd hr
  have step (x : Nat) :
      d * pay x + 2*((x+1)%(d*r)) ≤ 2*(x%(d*r)) + 2 := by
    rcases carry x (d*r) pos with ⟨hz, ha⟩ | hn
    · have h := Nat.mul_le_mul_left d (short x)
      rw [Nat.mul_left_comm d 2 r] at h
      omega
    · have zero : pay x = 0 := by
        by_cases bad : pay x = 0
        · exact bad
        have := rare x bad
        omega
      rw [zero, Nat.mul_zero]
      omega
  have potential (m : Nat) :
      d * bill pay s m + 2*((s+m)%(d*r)) ≤ 2*m + 2*(s%(d*r)) := by
    induction m with
    | zero => simp [bill]
    | succ m ih =>
      rw [bill, Nat.mul_add, ← Nat.add_assoc s m 1]
      have := step (s+m)
      omega
  have := potential n
  have := Nat.mod_lt s pos
  omega

#print axioms near
#print axioms discounted
end PrefixEarly
