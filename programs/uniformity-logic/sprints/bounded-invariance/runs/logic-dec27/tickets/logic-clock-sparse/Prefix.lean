import Std

namespace LogWindow

abbrev Bits := List Bool

/-- The old prefix ends just before the first new symbol seen by the leader.
    The window is exactly the g bits available before that fresh position. -/
def suffix (g : Nat) (x : Bits) := x.drop (x.length-g)

theorem retain (x : Bits) (g : Nat) (u : Bits) :
    suffix (g + u.length) (x ++ u) = suffix g x ++ u := by
  rw [suffix, suffix, List.length_append, Nat.add_sub_add_right,
      List.drop_append_of_le_length (Nat.sub_le _ _)]

/-- Iterating the inserted word preserves the seam even if the two
    occurrences are closer together than the window length. -/
def copies (u : Bits) : Nat → Bits
  | 0 => []
  | n+1 => copies u n ++ u

theorem keep {x u : Bits} {g : Nat} (fits : g ≤ x.length)
    (same : suffix g (x ++ u) = suffix g x) (n : Nat) :
    suffix g (x ++ copies u n) = suffix g x := by
  have replay (a : Bits) (h : g ≤ a.length) :
      suffix g (a ++ u) = suffix g (suffix g a ++ u) := by
    rw [← retain a g u]
    unfold suffix
    rw [List.length_drop]
    simp only [List.length_append]
    rw [List.drop_drop]
    congr 1
    omega
  induction n with
  | zero => simp [copies]
  | succ n ih =>
    rw [copies, ← List.append_assoc, replay _ (by simp; omega), ih,
        ← replay _ fits, same]

theorem pumped_size (x u y : Bits) (n : Nat) :
    (x ++ copies u (n+1) ++ y).length =
    (x ++ u ++ y).length + n*u.length := by
  have aux (k : Nat) : (copies u k).length = k*u.length := by
    induction k with
    | zero => simp [copies]
    | succ k ih => simp [copies, ih, Nat.succ_mul]
  simp only [List.length_append, aux, Nat.succ_mul]
  omega

/- A single step between fresh-symbol records. Fix the machine and
    the permitted gap before instantiating this partial function. -/
variable {S : Type} (δ : S → Bool → Option S)

def run (s : S) : Bits → Option S
  | [] => some s
  | b :: xs => (δ s b).bind (fun t => run t xs)

theorem concat (s : S) (x y : Bits) :
    run δ s (x ++ y) = (run δ s x).bind (fun t => run δ t y) := by
  induction x generalizing s with
  | nil => rfl
  | cons a x ih =>
    simp only [List.cons_append, run]
    cases δ s a with
    | none => rfl
    | some z => exact ih z

theorem replay {s : S} {u : Bits} (loop : run δ s u = some s) (n : Nat) :
    run δ s (copies u n) = some s := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [copies, concat, ih]
    exact loop

theorem pump {s a : S} {x u y : Bits}
    (start : run δ s x = some a) (loop : run δ a u = some a) (n : Nat) :
    run δ s (x ++ copies u n ++ y) = run δ a y := by
  rw [concat, concat, start]
  change (run δ a (copies u n)).bind (fun t => run δ t y) = _
  rw [replay δ loop]
  rfl

def L (m : Nat) := (m+1).log2 + 1

/-- Arithmetic after excluding duplicate records. -/
theorem loss {m Q d : Nat} (bound : m ≤ d + 4*Q*2^d) :
    L m ≤ d + L (4*Q) := by
  have small : d < 2^d := Nat.lt_pow_self (by decide)
  have a : m+1 ≤ 2^d * (4*Q+1) := by
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm (2^d)]
    omega
  have b : m+1 < 2^(d+L (4*Q)) := by
    rw [Nat.pow_add]
    exact Nat.lt_of_le_of_lt a (Nat.mul_lt_mul_of_pos_left Nat.lt_log2_self
      (Nat.pow_pos (by decide)))
  exact (Nat.log2_lt (by omega : m+1 ≠ 0)).mpr b

theorem below_one {m Q d a b : Nat} (bound : m ≤ d + 4*Q*2^d)
    (budget : b*d ≤ a*L m) (sub : a < b) :
    L m ≤ b * L (4*Q) := by
  have h := Nat.mul_le_mul_left b (loss bound)
  rw [Nat.mul_add] at h
  have k := Nat.mul_le_mul_right (L m) sub
  rw [Nat.succ_mul] at k
  omega

#print axioms keep
#print axioms pump
#print axioms pumped_size
#print axioms below_one
end LogWindow
