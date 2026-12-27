import Std

namespace ReturnClock

def L (m : Nat) := (m+1).log2 + 1

/-- LSB first. The empty string represents zero during recursion only. -/
def value : List Bool → Nat
  | [] => 0
  | b :: xs => b.toNat + 2 * value xs

def legal : List Bool → Prop
  | [] => True
  | b :: xs => (xs = [] → b = true) ∧ legal xs

theorem zero_iff {xs : List Bool} (h : legal xs) : value xs = 0 ↔ xs = [] := by
  induction xs with
  | nil => simp [value]
  | cons b xs ih =>
    rw [legal] at h
    have hv := ih h.2
    rw [value]
    have nz : b.toNat + 2 * value xs ≠ 0 := by
      intro e
      have := h.1 (hv.mp (by omega))
      simp [this] at e
    simp [nz]

theorem unique {xs ys : List Bool} (hx : legal xs) (hy : legal ys)
    (e : value xs = value ys) : xs = ys := by
  induction xs generalizing ys with
  | nil => exact ((zero_iff hy).mp e.symm).symm
  | cons b xs ih =>
    cases ys with
    | nil => exact (zero_iff hx).mp e
    | cons c ys =>
      rw [legal] at hx hy
      rw [value, value] at e
      have := b.toNat_le
      have := c.toNat_le
      have tail := ih hx.2 hy.2 (by omega)
      have bit : b = c := by
        cases b <;> cases c <;> simp at * <;> omega
      rw [tail, bit]

theorem exists_seed (n : Nat) : ∃ xs, legal xs ∧ value xs = n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hz : n = 0
    · exact ⟨[], trivial, hz.symm⟩
    obtain ⟨xs, hx, val⟩ := ih (n/2) (Nat.div_lt_self (by omega) (by decide))
    refine ⟨decide (n%2 = 1) :: xs, ?_, ?_⟩
    · rw [legal]
      refine ⟨?_, hx⟩
      intro eq
      have := (zero_iff hx).mpr eq
      simp
      omega
    · rw [value, val]
      by_cases b : n%2 = 1 <;> simp [b] <;> omega

theorem size_bounds {xs : List Bool} (h : legal xs) :
    value xs < 2^xs.length ∧ 2^xs.length ≤ 2 * value xs + 1 := by
  induction xs with
  | nil => decide
  | cons b xs ih =>
    rw [legal] at h
    have := ih h.2
    have := b.toNat_le
    rw [value, List.length_cons, Nat.pow_succ]
    by_cases z : xs = []
    · have := h.1 z
      simp [z, this, value]
    · cases xs with
      | nil => contradiction
      | cons c cs =>
        simp only [List.length_cons, Nat.pow_succ] at *
        omega

theorem seed_length {m : Nat} {xs : List Bool} (h : legal xs) (v : value xs = m+1) :
    xs.length = L m := by
  obtain ⟨lo, hi⟩ := size_bounds h
  rw [v] at lo hi
  have a := (Nat.log2_lt (by omega : m+1 ≠ 0)).mpr lo
  have b : 2^xs.length < 2^((m+1).log2+2) := by
    have : m+1 < 2^((m+1).log2+1) := Nat.lt_log2_self
    rw [Nat.pow_succ (n := 2) (m := (m+1).log2+1)]
    omega
  have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp b
  unfold L
  omega

def clock (d m : Nat) := 2*L m+3 + (2*L m+2)*(2^(d*L m)+m+1)

theorem length_mono {m n : Nat} (hm : m ≤ n) : L m ≤ L n := by
  apply Nat.succ_le_succ
  apply (Nat.le_log2 (by omega : n+1 ≠ 0)).mpr
  exact Nat.le_trans (Nat.log2_self_le (by omega)) (by omega)

theorem strict (d : Nat) {m n : Nat} (hm : m < n) : clock d m < clock d n := by
  have h := length_mono (Nat.le_of_lt hm)
  have := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.mul_le_mul_left d h)
  apply Nat.add_lt_add_of_le_of_lt (by omega)
  exact Nat.mul_lt_mul_of_le_of_lt (by omega) (by omega) (by omega)

theorem budget {K d : Nat} (hk : K ≤ d^2) (m : Nat) :
    K*(L m)^2 ≤ (L (clock d m))^2 := by
  have s : 2^(d*L m) ≤ clock d m + 1 := by
    have a := Nat.le_mul_of_pos_left (2^(d*L m)+m+1) (by omega : 0 < 2*L m+2)
    unfold clock
    omega
  have := (Nat.le_log2 (by omega : clock d m + 1 ≠ 0)).mpr s
  apply Nat.le_trans (Nat.mul_le_mul_right _ hk)
  rw [← Nat.mul_pow]
  exact Nat.pow_le_pow_left (Nat.le.step this) 2

#print axioms unique
#print axioms exists_seed
#print axioms seed_length
#print axioms strict
#print axioms budget
end ReturnClock
