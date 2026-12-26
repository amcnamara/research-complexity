import Std

/- Semantic check of a shared selector. Each list entry counts the true
   copies of one NOT output. The input s counts true wires available so far.
   There is no assumption of a primitive weighted gate in the circuit. -/
namespace BandCheck

def copies (m : Nat) : Nat → Nat → List Nat
  | 0, _ => []
  | i + 1, s =>
    let delta := if m - 2^i ≤ s then 0 else 2^i
    delta :: copies m i (s + delta)

theorem complement (m k s : Nat) (low : s < m) (room : m ≤ s + 2^k) :
    (copies m k s).length = k ∧ s + (copies m k s).sum + 1 = m := by
  induction k generalizing s with
  | zero =>
    simp only [Nat.pow_zero] at room
    exact ⟨rfl, by change s + 0 + 1 = m; omega⟩
  | succ i ih =>
    rw [Nat.pow_succ] at room
    let delta := if m - 2^i ≤ s then 0 else 2^i
    have bounds : s + delta < m ∧ m ≤ s + delta + 2^i := by
      dsimp [delta]
      split <;> omega
    obtain ⟨len, total⟩ := ih (s + delta) bounds.1 bounds.2
    change (delta :: copies m i (s + delta)).length = _ ∧
      s + (delta :: copies m i (s + delta)).sum + 1 = m
    exact ⟨congrArg Nat.succ len, by rw [List.sum_cons, ← Nat.add_assoc]; exact total⟩

/-- A positive lower threshold and one threshold on the emitted copies. -/
def mask (m k q j : Nat) : Prop :=
  j ≤ q ∧ m - 1 - j ≤ (copies m k q).sum

theorem one_hot {m k q : Nat} (hq : q < m) (hk : m ≤ 2^k) (j : Nat) :
    mask m k q j ↔ j = q := by
  have := (complement m k q hq (by omega)).2
  unfold mask
  omega

/-- Only the selected template needs a guarantee, and only below the top.
    'top' is the target at all ones, 'value' its value on the current input. -/
theorem lookup {m k q w n : Nat} (hq : q < m) (hk : m ≤ 2^k) (hw : w ≤ n)
    (H : Nat → Prop) (top value : Prop) (mono : value → top)
    (endpoint : w = n → top → value) (inside : w < n → (H q ↔ value)) :
    (top ∧ (w = n ∨ ∃ j, j < m ∧ mask m k q j ∧ H j)) ↔ value := by
  constructor
  · rintro ⟨t, h | ⟨j, _, selected, hj⟩⟩
    · exact endpoint h t
    · rw [(one_hot hq hk j).mp selected] at hj
      by_cases h : w = n
      · exact endpoint h t
      · exact (inside (by omega)).mp hj
  · intro v
    refine ⟨mono v, ?_⟩
    by_cases h : w = n
    · exact Or.inl h
    · exact Or.inr ⟨q, hq, (one_hot hq hk q).mpr rfl, (inside (by omega)).mpr v⟩

/-- For every weight except the top, the raw quotient is a valid index
    and its padded assignment falls in the promise. -/
theorem padded {n d w : Nat} (hd : 0 < d) (hw : w < n) :
    w / d < (n - 1) / d + 1 ∧
    2*n - d * (w / d) ≤ 3*n ∧
    2*n ≤ (2*n - d * (w / d)) + w ∧ (2*n - d * (w / d)) + w < 2*n + d := by
  have := Nat.mod_add_div w d
  have := Nat.mod_lt w hd
  have bound : w / d ≤ (n - 1) / d := by
    rw [Nat.le_div_iff_mul_le hd, Nat.mul_comm]
    omega
  omega

/-- An interior hard-cube weight after adding 2n-1 ones. -/
theorem interior {n d w : Nat} (hd : d ≤ n) (pos : 0 < w)
    (lt : w < 3 * ((d + 1) / 3)) :
    2*n ≤ (2*n - 1) + w ∧ (2*n - 1) + w < 2*n + d := by
  omega

#print axioms complement
#print axioms one_hot
#print axioms lookup
#print axioms padded
#print axioms interior
end BandCheck
