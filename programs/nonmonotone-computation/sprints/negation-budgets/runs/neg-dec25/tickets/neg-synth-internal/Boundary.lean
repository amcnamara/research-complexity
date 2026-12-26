import Std

/- Arithmetic of converting a rational success threshold to a uniform tape.
   a/t is the requested probability, b the allowed falls per frozen trial,
   H the number of tape words. No assumptions about the circuit theorems here. -/
namespace FairThreshold

def hits (a t H : Nat) := (H * a + t - 1) / t
def excess (a t H : Nat) := t * hits a t H - H * a
def width (a t b : Nat) := t * b / (2 * a - t)
def capacity (a t b H : Nat) := H * b / (2 * hits a t H - H)

variable {a t b H : Nat}

theorem ceiling (a H : Nat) (ht : 0 < t) :
    t * hits a t H = H * a + excess a t H ∧ excess a t H < t := by
  have h₁ := Nat.div_add_mod (H * a + t - 1) t
  have h₂ := Nat.mod_lt (H * a + t - 1) ht
  unfold excess hits
  omega

theorem exact_grid (a H : Nat) (ht : 0 < t) :
    excess a t H = 0 ↔ t ∣ H * a := by
  obtain ⟨e, lt⟩ := ceiling a H ht
  constructor
  · intro h
    exact ⟨hits a t H, by omega⟩
  · rintro ⟨y, hy⟩
    rw [hy] at e
    by_cases h : hits a t H ≤ y
    · have := Nat.mul_le_mul_left t h
      omega
    · have k := Nat.mul_le_mul_left t (show y + 1 ≤ hits a t H by omega)
      rw [Nat.mul_add, Nat.mul_one] at k
      omega

theorem signed_count (ht : 0 < t) (ha : t < 2*a) (hH : 0 < H) :
    t * (2 * hits a t H - H) = H * (2*a-t) + 2 * excess a t H ∧
    0 < 2 * hits a t H - H := by
  obtain ⟨e, _⟩ := ceiling a H ht
  have hn := Nat.mul_lt_mul_of_pos_left ha hH
  rw [Nat.mul_left_comm H 2] at hn
  have eq : t * (2 * hits a t H - H) = H * (2*a-t) + 2 * excess a t H := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_left_comm t 2, e, Nat.mul_comm t H,
        Nat.mul_sub_left_distrib, Nat.mul_left_comm H 2]
    omega
  refine ⟨eq, ?_⟩
  have hp := Nat.mul_pos hH (show 0 < 2*a-t by omega)
  apply Nat.pos_of_ne_zero
  intro hz
  rw [hz, Nat.mul_zero] at eq
  omega


theorem fits (b v : Nat) (ht : 0 < t) (ha : t < 2*a) (hH : 0 < H) :
    v ≤ capacity a t b H ↔
    H * (v * (2*a-t)) + 2*v*excess a t H ≤ H * (t*b) := by
  obtain ⟨eq, hw⟩ := signed_count ht ha hH
  unfold capacity
  rw [Nat.le_div_iff_mul_le hw]
  have scale {x y : Nat} : x ≤ y ↔ t*x ≤ t*y :=
    ⟨Nat.mul_le_mul_left t, fun h => Nat.le_of_mul_le_mul_left h ht⟩
  rw [scale, Nat.mul_left_comm t v, eq, Nat.mul_add]
  simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

theorem never_gains (b : Nat) (ht : 0 < t) (ha : t < 2*a) (hH : 0 < H) :
    capacity a t b H ≤ width a t b := by
  have k := (fits b (capacity a t b H) ht ha hH).mp (Nat.le_refl _)
  rw [width, Nat.le_div_iff_mul_le (show 0 < 2*a-t by omega)]
  exact Nat.le_of_mul_le_mul_left (Nat.le_trans (Nat.le_add_right _ _) k) hH

theorem remainder_test (b : Nat) (ht : 0 < t) (ha : t < 2*a) (hH : 0 < H) :
    capacity a t b H = width a t b ↔
    2 * width a t b * excess a t H ≤ H * (t*b % (2*a-t)) := by
  have total : H * (t*b) =
      H * (width a t b * (2*a-t)) + H * (t*b % (2*a-t)) := by
    unfold width
    rw [← Nat.mul_add, Nat.mul_comm (t*b / (2*a-t)), Nat.div_add_mod]
  have h : capacity a t b H = width a t b ↔ width a t b ≤ capacity a t b H :=
    ⟨fun e => Nat.le_of_eq e.symm, fun k => Nat.le_antisymm (never_gains b ht ha hH) k⟩
  rw [h, fits b _ ht ha hH, total, Nat.add_le_add_iff_left]


theorem at_boundary (ht : 0 < t) (ha : t < 2*a) (hH : 0 < H)
    (hw : 0 < width a t b) (h : 2*a-t ∣ t*b) :
    capacity a t b H = width a t b ↔ t ∣ H*a := by
  rw [remainder_test b ht ha hH, Nat.mod_eq_zero_of_dvd h, Nat.mul_zero,
      Nat.le_zero, Nat.mul_eq_zero, exact_grid a H ht]
  omega

theorem fits_with_gap (ht : 0 < t) (ha : t < 2*a) (hH : 0 < H)
    (h : ¬ (2*a-t ∣ t*b)) (hbig : 2 * width a t b * (t-1) ≤ H) :
    capacity a t b H = width a t b := by
  rw [remainder_test b ht ha hH]
  have r : 1 ≤ t*b % (2*a-t) := by
    rw [Nat.dvd_iff_mod_eq_zero] at h
    omega
  have z := (ceiling a H ht).2
  exact Nat.le_trans (Nat.mul_le_mul_left _ (show excess a t H ≤ t-1 by omega))
    (Nat.le_trans hbig (by simpa using Nat.mul_le_mul_left H r))

theorem bounded_tape (ht : 0 < t) (ha : t < 2*a) (hw : 0 < width a t b) :
    (∃ h : Nat, capacity a t b (2^h) = width a t b) ↔
    (¬ (2*a-t ∣ t*b)) ∨ ∃ h : Nat, t ∣ 2^h * a := by
  constructor
  · rintro ⟨h, he⟩
    by_cases k : 2*a-t ∣ t*b
    · exact Or.inr ⟨h, (at_boundary ht ha (Nat.pow_pos (by decide)) hw k).mp he⟩
    exact Or.inl k
  · rintro (k | ⟨h, he⟩)
    · refine ⟨2 * width a t b * (t-1), fits_with_gap ht ha (Nat.pow_pos (by decide)) k ?_⟩
      exact Nat.le_of_lt Nat.lt_two_pow_self
    · refine ⟨h, ?_⟩
      rw [remainder_test b ht ha (Nat.pow_pos (by decide)),
          (exact_grid a (2^h) ht).mpr he, Nat.mul_zero]
      exact Nat.zero_le _

example : capacity 5 7 1 4 = width 5 7 1 := by decide
example : capacity 5 7 3 4 < width 5 7 3 := by decide

#print axioms ceiling
#print axioms remainder_test
#print axioms never_gains
#print axioms at_boundary
#print axioms fits_with_gap
#print axioms bounded_tape

end FairThreshold
