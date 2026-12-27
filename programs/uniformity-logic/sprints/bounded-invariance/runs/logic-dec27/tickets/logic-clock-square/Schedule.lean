import Std

/- Arithmetic and layout for the square-log clock. A true block carries a
   digit. The last block has a separate end flag, omitted in this layout. -/
namespace SquareSchedule

def expand : List Bool → List Bool
  | [] => [true]
  | false :: xs => false :: expand xs
  | true :: xs => true :: false :: false :: expand xs

def layout : Nat → List Bool
  | 0 => []
  | j+1 => expand (layout j)

theorem expansion (xs : List Bool) :
    (expand xs).length = xs.length + 2 * xs.count true + 1 ∧
    (expand xs).count true = xs.count true + 1 := by
  induction xs with
  | nil => decide
  | cons a xs ih =>
    cases a <;> simp [expand, List.count_cons, ih.1, ih.2] <;> omega

theorem shape (j : Nat) :
    (layout j).length = j ^ 2 ∧ (layout j).count true = j := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [layout, (expansion _).1, (expansion _).2, ih.1, ih.2]
    simp only [Nat.pow_two, Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    simp only [and_true]
    omega

/-- Time t gives t+1 history rows, starting with the initial row. -/
def height (t : Nat) := (t+1).log2 + 1

theorem height_pos (t : Nat) : 0 < height t := Nat.succ_pos _

theorem height_le (t : Nat) : height t ≤ t+1 := by
  have h := Nat.log2_self_le (n := t+1) (by omega)
  have w := Nat.lt_two_pow_self (n := (t+1).log2)
  unfold height
  omega

theorem height_mono {t u : Nat} (h : t ≤ u) : height t ≤ height u := by
  apply Nat.succ_le_succ
  apply (Nat.le_log2 (by omega : u+1 ≠ 0)).2
  exact Nat.le_trans (Nat.log2_self_le (by omega)) (by omega)

theorem top_bit (t j : Nat) (hj : 0 < j) :
    (2 ^ (j-1) ≤ t+1 ∧ t+1 < 2 ^ j) ↔ j = height t := by
  have h : t+1 ≠ 0 := by omega
  rw [← Nat.le_log2 h, ← Nat.log2_lt h, height]
  omega

theorem ceiling (t : Nat) :
    2 ^ (height t - 1) < t+2 ∧ t+2 ≤ 2 ^ height t := by
  have := (top_bit t _ (height_pos t)).2 rfl
  omega

/-- The header and the first j complete timer phases, in bits. -/
def paid (b p : Nat) : Nat → Nat
  | 0 => 2 ^ p
  | i+1 => paid b p i + b * (i+1)^2 * (2 ^ p)^(i+2)

def size (b p t : Nat) :=
  paid b p (height t) + b * height t ^ 2 * (t+1)

theorem credit {b : Nat} (hb : 0 < b) (p i : Nat) :
    2 ^ (p * (i+1)) ≤ paid b p i := by
  cases i with
  | zero => simp [paid]
  | succ i =>
    rw [paid, Nat.pow_mul]
    exact Nat.le_trans
      (Nat.le_mul_of_pos_left _ (Nat.mul_pos hb (Nat.pow_pos (Nat.succ_pos i))))
      (Nat.le_add_left _ _)

/-- Even a partially read attempt at the next width has enough prefix.
    Input length n includes all bits present, including any malformed suffix. -/
theorem lag {b p i n g : Nat} (hb : 0 < b) (hp : b ≤ p^2)
    (prefixLen : paid b p i ≤ n) (gap : g ≤ b * (i+1)^2) :
    g ≤ height n ^ 2 := by
  have h : p * (i+1) ≤ (n+1).log2 := by
    apply (Nat.le_log2 (by omega : n+1 ≠ 0)).2
    exact Nat.le_trans (credit hb p i) (by omega)
  calc
    g ≤ b * (i+1)^2 := gap
    _ ≤ p^2 * (i+1)^2 := Nat.mul_le_mul_right _ hp
    _ = (p * (i+1))^2 := (Nat.mul_pow _ _ _).symm
    _ ≤ height n ^ 2 := Nat.pow_le_pow_left (by unfold height; omega) _

theorem paid_mono (b p : Nat) {j k : Nat} (h : j ≤ k) :
    paid b p j ≤ paid b p k := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih =>
    rw [paid]
    exact Nat.le_trans ih (Nat.le_add_right _ _)

theorem strict {b : Nat} (hb : 0 < b) (p : Nat) {t u : Nat} (h : t < u) :
    size b p t < size b p u := by
  have hm := height_mono (Nat.le_of_lt h)
  have a := paid_mono b p hm
  have w := Nat.mul_le_mul_left b (Nat.pow_le_pow_left hm 2)
  have d := Nat.mul_lt_mul_of_pos_left (Nat.succ_lt_succ h)
    (Nat.mul_pos hb (Nat.pow_pos (n := 2) (height_pos t)))
  have e := Nat.mul_le_mul_right (u+1) w
  exact Nat.add_lt_add_of_le_of_lt a (Nat.lt_of_lt_of_le d e)

/-- Exact comparison suffices for both polarities of an inclusive cutoff. -/
theorem cutoff {b : Nat} (hb : 0 < b) (p t u : Nat) :
    size b p t ≤ size b p u ↔ t ≤ u := by
  have a : t < u → size b p t < size b p u := strict hb p
  have d : u < t → size b p u < size b p t := strict hb p
  rcases Nat.lt_trichotomy t u with h|h|h
  · have := a h
    omega
  · simp [h]
  · have := d h
    omega

theorem prefix_bound (b p j : Nat) {i : Nat} (h : i ≤ j) :
    paid b p i ≤ 2 ^ p + (b * j ^ 2 * (2 ^ p)^(j+1)) * i := by
  induction i with
  | zero => simp [paid]
  | succ i ih =>
    rw [paid, Nat.mul_succ _ i, ← Nat.add_assoc]
    apply Nat.add_le_add (ih (by omega))
    exact Nat.mul_le_mul (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h 2))
      (Nat.pow_le_pow_right (Nat.pow_pos (by decide)) (Nat.succ_le_succ h))

theorem polynomial (b p t : Nat) :
    size b p t ≤ 2^p + b * (t+1)^2 * ((2 * (t+1))^p * 2^p) * (t+1)
      + b * (t+1)^2 * (t+1) := by
  have h := height_le t
  have w := Nat.mul_le_mul_left b (Nat.pow_le_pow_left h 2)
  have d : 2 ^ height t ≤ 2 * (t+1) := by
    rw [height, Nat.pow_succ, Nat.mul_comm]
    exact Nat.mul_le_mul_left _ (Nat.log2_self_le (by omega))
  have e : (2^p)^(height t + 1) ≤ (2 * (t+1))^p * 2^p := by
    rw [Nat.pow_succ, ← Nat.pow_mul, Nat.mul_comm p, Nat.pow_mul]
    exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_left d p)
  apply Nat.add_le_add _ (Nat.mul_le_mul_right _ w)
  apply Nat.le_trans (prefix_bound b p (height t) (Nat.le_refl _))
  exact Nat.add_le_add_left (Nat.mul_le_mul (Nat.mul_le_mul w e) h) _

#print axioms polynomial
#print axioms shape
#print axioms top_bit
#print axioms ceiling
#print axioms lag
#print axioms cutoff
end SquareSchedule

namespace SquareSchedule

/- One Boolean per bit read by the leader. True denotes a paused trailer.
   In-place finite tests do not move either head. The empty old layout
   encodes the very first attempt after the synchronous header. -/
def moves (b : Nat) : List Bool → List Bool
  | [] => List.replicate b true
  | false :: xs => List.replicate b false ++ moves b xs
  | true :: xs => List.replicate b false ++ List.replicate (2*b) true ++ moves b xs

theorem move_counts (b : Nat) (xs : List Bool) :
    (moves b xs).count false = b * xs.length ∧
    (moves b xs).count true = b * (2 * xs.count true + 1) := by
  induction xs with
  | nil => simp [moves, List.count_replicate]
  | cons a xs ih =>
    cases a <;> simp [moves, List.count_cons, List.count_replicate,
      ih.1, ih.2, Nat.mul_add, Nat.mul_comm 2 b] <;> omega

/-- Simulate the two positions, with the trailer listed first. -/
def walk (rear lead : Nat) : List Bool → Nat × Nat
  | [] => (rear, lead)
  | true :: xs => walk rear (lead+1) xs
  | false :: xs => walk (rear+1) (lead+1) xs

theorem positions (rear lead : Nat) (xs : List Bool) :
    walk rear lead xs = (rear + xs.count false, lead + xs.count false + xs.count true) := by
  induction xs generalizing rear lead with
  | nil => simp [walk]
  | cons a xs ih =>
    cases a <;> simp [walk, ih, List.count_cons] <;> omega

theorem area (b i : Nat) : b * i^2 + b * (2*i + 1) = b * (i+1)^2 := by
  rw [← Nat.mul_add]
  congr 1
  simp only [Nat.pow_two, Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
  omega

/-- On completion the trailer reaches the former leader and the new
    separation is exactly one new row. -/
theorem alignment (b i rear lead : Nat) (h : lead = rear + b * i^2) :
    walk rear lead (moves b (layout i)) = (lead, lead + b * (i+1)^2) := by
  rw [positions, (move_counts _ _).1, (move_counts _ _).2, (shape i).1, (shape i).2,
    Nat.add_assoc lead, area, ← h]

/-- Any stopping point in the attempted growth, including a cut within a
    block, is safe as soon as the previous phases are complete. -/
theorem growth_prefix {b p i n rear lead : Nat} (hb : 0 < b) (hp : b ≤ p^2)
    (prefixLen : paid b p i ≤ n) (h : lead = rear + b * i^2)
    (xs : List Bool) (cut : xs <+: moves b (layout i)) :
    let result := walk rear lead xs
    result.1 ≤ result.2 ∧ result.2 - result.1 ≤ height n ^ 2 := by
  have w := cut.count_le true
  rw [(move_counts _ _).2, (shape i).2] at w
  rw [positions]
  simp only
  constructor
  · omega
  · apply lag hb hp prefixLen
    have := area b i
    omega

#print axioms alignment
#print axioms growth_prefix
end SquareSchedule
