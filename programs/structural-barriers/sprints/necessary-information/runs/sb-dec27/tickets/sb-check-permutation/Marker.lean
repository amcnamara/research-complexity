import Mathlib.Data.List.Rotate
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace TurnCheck

/-! The name of a block is a binary word with a leading one. While waiting
for turn t, its first t bits have been dropped. The other address will
restore those bits in the gaps before t. -/

def push (z : ℕ) (b : Bool) := 2 * z + b.toNat
def code (y : List Bool) := y.foldl push 1

@[simp] theorem empty : code [] = 1 := rfl

@[simp] theorem more (y : List Bool) (b : Bool) :
    code (y ++ [b]) = push (code y) b := by
  simp [code, List.foldl_append]

theorem size (y : List Bool) :
    2 ^ y.length ≤ code y ∧ code y < 2 * 2 ^ y.length := by
  induction y using List.reverseRecOn with
  | nil => simp
  | append_singleton y b h =>
    rw [more, List.length_append, List.length_singleton, pow_succ]
    have := b.toNat_lt
    unfold push
    omega

theorem unique : Function.Injective code := by
  intro y
  induction y using List.reverseRecOn with
  | nil =>
    intro z h
    have a := (size z).1
    have b : z.length < 2 ^ z.length := Nat.lt_two_pow_self
    rw [empty] at h
    exact (List.eq_nil_of_length_eq_zero (by omega : z.length = 0)).symm
  | append_singleton y b ih =>
    intro z
    induction z using List.reverseRecOn with
    | nil =>
      intro h
      have a := (size y).1
      have c : 0 < (2:ℕ) ^ y.length := by positivity
      rw [more, empty] at h
      unfold push at h
      omega
    | append_singleton z d _ =>
      intro h
      rw [more, more] at h
      unfold push at h
      have h₁ := b.toNat_lt
      have h₂ := d.toNat_lt
      have e := ih (show code y = code z by omega)
      have bits : b.toNat = d.toNat := by omega
      have eq : b = d := by cases b <;> cases d <;> simp_all
      rw [e, eq]

def before (y : List Bool) (t c : ℕ) :=
  if c < t then 2 * 2^y.length + t else code ((y.take c).drop t)

def update (m c z : ℕ) (b : Bool) :=
  if 2 * 2^m ≤ z then (if c + 1 = z - 2 * 2^m then 1 else z)
  else push z b

theorem before_size (y : List Bool) {t : ℕ} (ht : t < y.length) (c : ℕ) :
    before y t c < 3 * 2^y.length := by
  have a := (size ((y.take c).drop t)).2
  have b := Nat.pow_le_pow_right (by decide : 0 < 2)
    (show ((y.take c).drop t).length ≤ y.length by
      rw [List.length_drop, List.length_take]; omega)
  have d : y.length < 2 ^ y.length := Nat.lt_two_pow_self
  unfold before
  split <;> omega

theorem update_correct (y : List Bool) (t : ℕ) {c : ℕ} (hc : c < y.length) :
    update y.length c (before y t c) y[c] = before y t (c+1) := by
  unfold before update
  by_cases e : c < t
  · rw [if_pos e, if_pos (Nat.le_add_right _ _), Nat.add_sub_cancel_left]
    by_cases f : c + 1 = t
    · subst t
      rw [if_pos rfl, if_neg (by omega : ¬ c + 1 < c + 1),
          List.drop_eq_nil_of_le (by rw [List.length_take]; omega), empty]
    · rw [if_neg f, if_pos (show c + 1 < t by omega)]
  · have len := List.length_take_of_le hc.le
    have a := (size ((y.take c).drop t)).2
    have b := Nat.pow_le_pow_right (by decide : 0 < 2)
      (show ((y.take c).drop t).length ≤ y.length by rw [List.length_drop, len]; omega)
    rw [if_neg e, if_neg (by omega : ¬ 2 * 2^y.length ≤ code ((y.take c).drop t)),
        if_neg (by omega : ¬ c + 1 < t), List.take_succ_eq_append_getElem hc,
        List.drop_append_of_le_length (by omega : t ≤ (y.take c).length), more]

/-- Even on a mismatch the second address supplies just j bits, so
the selected turn remains correct. -/
def waiting (y z : List Bool) (t j : ℕ) := code (y.drop t ++ z.take j)

theorem enter (y z : List Bool) {t : ℕ} (ht : t < y.length) :
    before y t y.length = waiting y z t 0 := by
  simp [before, waiting, not_lt.mpr ht.le]

theorem restore (y z : List Bool) (t : ℕ) {j : ℕ} (hj : j < z.length) :
    push (waiting y z t j) z[j] = waiting y z t (j+1) := by
  rw [waiting, waiting, List.take_succ_eq_append_getElem hj, ← List.append_assoc, more]

theorem fits (y z : List Bool) {t j : ℕ} (ht : t < y.length) (hj : j ≤ t) :
    waiting y z t j < 2 * 2^y.length := by
  have a := (size (y.drop t ++ z.take j)).2
  have b := Nat.pow_le_pow_right (by decide : 0 < 2)
    (show (y.drop t ++ z.take j).length ≤ y.length by
      rw [List.length_append, List.length_drop, List.length_take]; omega)
  unfold waiting
  omega

theorem active (y z : List Bool) (same : z.length = y.length)
    {t j : ℕ} (ht : t < y.length) (hj : j ≤ t) :
    2^y.length ≤ waiting y z t j ↔ j = t := by
  have a := size (y.drop t ++ z.take j)
  rw [List.length_append, List.length_drop, List.length_take_of_le
    (show j ≤ z.length by omega)] at a
  unfold waiting
  constructor
  · intro h
    by_contra ne
    have b := Nat.pow_le_pow_right (by decide : 0 < 2)
      (show y.length - t + j + 1 ≤ y.length by omega)
    rw [pow_succ] at b
    omega
  · rintro rfl
    rw [show y.length - j + j = y.length by omega] at a
    exact a.1

/-- Comparison against a rotated layer name identifies exactly the right
block on equal addresses. -/
theorem identifies (y w : List Bool) {t j : ℕ}
    (len : w.length = y.length) (ht : t < y.length) (hj : j ≤ t) :
    waiting y y t j = code (w.rotate j) ↔ j = t ∧ y = w := by
  constructor
  · intro h
    have p := (size (w.rotate j)).1
    rw [List.length_rotate, len, ← h] at p
    have eq := (active y y rfl ht hj).mp p
    subst j
    rw [waiting, ← List.rotate_eq_drop_append_take ht.le] at h
    exact ⟨rfl, List.rotate_injective t (unique h)⟩
  · rintro ⟨rfl, rfl⟩
    rw [waiting, ← List.rotate_eq_drop_append_take ht.le]

/-- On any two addresses the active name occurs in the selected turn,
even if the equality test will later reject. -/
theorem available (y z : List Bool) (same : z.length = y.length)
    {t : ℕ} (ht : t < y.length) :
    ∃ w : List Bool, w.length = y.length ∧ waiting y z t t = code (w.rotate t) := by
  let q := y.drop t ++ z.take t
  have h : q.length = y.length := by
    unfold q
    rw [List.length_append, List.length_drop, List.length_take_of_le (by omega : t ≤ z.length)]
    omega
  refine ⟨q.rotate (q.length - t), (List.length_rotate _ _).trans h, ?_⟩
  rw [List.rotate_rotate, Nat.sub_add_cancel (by omega : t ≤ q.length), List.rotate_length]
  rfl

/-- The data field below 4U and the two parity bits fit together. -/
theorem pack {m z c : ℕ} (hz : z < 4 * 2^m) (hc : c < 4) :
    4 * z + c < 2^(m+4) := by
  rw [pow_add]
  omega

#print axioms size
#print axioms unique
#print axioms before_size
#print axioms update_correct
#print axioms enter
#print axioms restore
#print axioms fits
#print axioms active
#print axioms identifies
#print axioms available
#print axioms pack

end TurnCheck
