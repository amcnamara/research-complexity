import Std

/- Arithmetic audit of the published score. All statements are about
   supplied witnesses and records. No graph search or evaluation routine. -/
namespace OneBitScore

/-- Counts of selected singles and selected unordered pairs on binary data.
    Prepending a selected entry adds one pair per selected later entry. -/
inductive Counts : List Int → Int → Int → Prop
  | nil : Counts [] 0 0
  | cons {x t p : Int} {xs : List Int} (bit : x = 0 ∨ x = 1) (tail : Counts xs t p) :
      Counts (x :: xs) (x + t) (x * t + p)

theorem square {xs : List Int} {t p : Int} (counts : Counts xs t p) :
    t * t = t + 2 * p := by
  induction counts with
  | nil => decide
  | @cons x t p xs bit _ ih =>
    rcases bit with rfl | rfl
    · simpa using ih
    · simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
      omega

/-- The pair penalty u is extra to the contribution of all p pairs. -/
theorem coefficients {xs : List Int} {t p y : Int} (counts : Counts xs t p)
    (bit : y = 0 ∨ y = 1) (k u : Int) :
    -t + (1 - k*k)*y - 2*p - u + 2*k*(t*y) =
    y - (t - k*y)*(t - k*y) - u := by
  have h := square counts
  rcases bit with rfl | rfl
  · simp only [Int.mul_zero, Int.sub_zero]
    omega
  · simp only [Int.mul_one, Int.mul_assoc, Int.sub_mul, Int.mul_sub]
    rw [Int.mul_comm t k]
    omega

theorem score {y t k u z : Int} (bit : y = 0 ∨ y = 1) (penalty : 0 ≤ u)
    (eq : z = y - (t - k*y)*(t - k*y) - u) :
    z ≤ 1 ∧ (z = 1 ↔ y = 1 ∧ t = k ∧ u = 0) := by
  have sq : 0 ≤ (t - k*y)*(t - k*y) := by
    by_cases h : 0 ≤ t - k*y
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  refine ⟨by omega, ?_⟩
  constructor
  · intro hz
    have hy : y = 1 := by omega
    have zero : (t - k*y)*(t - k*y) = 0 := by omega
    rw [hy, Int.mul_one, Int.mul_eq_zero] at zero
    omega
  · rintro ⟨hy, ht, hu⟩
    simpa [hy, ht, hu] using eq

/-- Only the value is observed. No uniqueness or tie-breaking premise. -/
theorem lastBit {α : Type} (y t u z : α → Int) (k best observed : Int)
    (bits : ∀ x, y x = 0 ∨ y x = 1) (nonneg : ∀ x, 0 ≤ u x)
    (scores : ∀ x, z x = y x - (t x - k*y x)*(t x - k*y x) - u x)
    (baseline : ∃ x, z x = 0) (upper : ∀ x, z x ≤ best)
    (attained : ∃ x, z x = best) (parity : observed % 2 = best % 2) :
    (best = 0 ∨ best = 1) ∧ observed % 2 = best ∧
    (observed % 2 = 1 ↔ ∃ x, y x = 1 ∧ t x = k ∧ u x = 0) := by
  obtain ⟨a, ha⟩ := attained
  obtain ⟨b, hb⟩ := baseline
  have low := upper b
  have high := score (bits a) (nonneg a) (scores a)
  refine ⟨by omega, by omega, ?_⟩
  constructor
  · intro h
    exact ⟨a, high.2.mp (by omega)⟩
  · rintro ⟨x, hx⟩
    have hit := (score (bits x) (nonneg x) (scores x)).2.mpr hx
    have le := upper x
    omega

#print axioms coefficients
#print axioms lastBit

end OneBitScore
