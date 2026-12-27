import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range

/- One tape, after fixing a common legal sequence of machine instructions.
   x i is the position after i transitions. The last configuration is included. -/
namespace SquareVisits

open Finset

def visited (x : ℕ → ℕ) (t : ℕ) : Finset ℕ :=
  (range (t+1)).image x

theorem fills {x : ℕ → ℕ} {t : ℕ} (zero : x 0 = 0)
    (step : ∀ i, i < t → x (i+1) ≤ x i + 1)
    (i : ℕ) (hi : i ≤ t) : range (x i + 1) ⊆ visited x t := by
  have seen (j : ℕ) (hj : j ≤ t) : x j ∈ visited x t :=
    mem_image.mpr ⟨j, mem_range.mpr (by omega), rfl⟩
  induction i with
  | zero =>
    intro z hz
    have := mem_range.mp hz
    have e : z = x 0 := by omega
    exact e.symm ▸ seen 0 (by omega)
  | succ i ih =>
    intro z hz
    have := mem_range.mp hz
    by_cases e : z = x (i+1)
    · exact e.symm ▸ seen (i+1) hi
    · have := step i (by omega)
      exact ih (by omega) (mem_range.mpr (by omega))

theorem fits {x : ℕ → ℕ} {t w : ℕ} (zero : x 0 = 0)
    (step : ∀ i, i < t → x (i+1) ≤ x i + 1) :
    (visited x t).card ≤ w ↔ ∀ i, i ≤ t → x i < w := by
  constructor
  · intro h i hi
    have := card_le_card (fills zero step i hi)
    rw [card_range] at this
    omega
  · intro h
    have sub : visited x t ⊆ range w := by
      intro z hz
      obtain ⟨j, hj, rfl⟩ := mem_image.mp hz
      exact mem_range.mpr (h j (Nat.le_of_lt_succ (mem_range.mp hj)))
    simpa using card_le_card sub

/-- Row checks on one tape. A mark in a new row must be justified by
    a neighboring old mark following the chosen move. Each row needs
    at least one mark. Uniqueness will follow even without testing it. -/
structure Marks (w t : ℕ) (move : ℕ → ℕ → ℕ) (mark : ℕ → ℕ → Prop) : Prop where
  init : ∀ p, p < w → (mark 0 p ↔ p = 0)
  live : ∀ i, i ≤ t → ∃ p, p < w ∧ mark i p
  link : ∀ i, i < t → ∀ p, p < w → (mark (i+1) p ↔
    ∃ q, q < w ∧ q ≤ p+1 ∧ p ≤ q+1 ∧ mark i q ∧ move i q = p)

variable {x : ℕ → ℕ} {t w : ℕ} {move : ℕ → ℕ → ℕ}

theorem forced (zero : x 0 = 0) (run : ∀ i, i < t → move i (x i) = x (i+1))
    {mark : ℕ → ℕ → Prop} (rows : Marks w t move mark) :
    ∀ i, i ≤ t → ∀ p, p < w → mark i p → p = x i := by
  intro i hi
  induction i with
  | zero =>
    intro p hp m
    exact ((rows.init p hp).mp m).trans zero.symm
  | succ i ih =>
    intro p hp m
    obtain ⟨q, hq, _, _, old, eq⟩ := (rows.link i hi p hp).mp m
    rw [ih (by omega) q hq old] at eq
    exact eq.symm.trans (run i hi)

theorem marks_iff (zero : x 0 = 0) (run : ∀ i, i < t → move i (x i) = x (i+1))
    (up : ∀ i, i < t → x (i+1) ≤ x i + 1)
    (down : ∀ i, i < t → x i ≤ x (i+1) + 1) :
    (∃ mark, Marks w t move mark) ↔ (visited x t).card ≤ w := by
  rw [fits zero up]
  constructor
  · rintro ⟨mark, rows⟩ i hi
    obtain ⟨p, hp, hm⟩ := rows.live i hi
    rw [← forced zero run rows i hi p hp hm]
    exact hp
  · intro bounded
    refine ⟨fun i p => p = x i, ?_, ?_, ?_⟩
    · intro p _
      simp [zero]
    · intro i hi
      exact ⟨x i, bounded i hi, rfl⟩
    · intro i hi p _
      constructor
      · intro e
        subst p
        exact ⟨x i, bounded i hi.le, down i hi, up i hi, rfl, run i hi⟩
      · rintro ⟨q, _, _, _, hq, e⟩
        rw [hq] at e
        exact e.symm.trans (run i hi)

/-- The row counter starts at one. Only the terminal count selects the
    space budget. There is no extra condition at any earlier time. -/
theorem final_budget (c j : ℕ) (hj : 0 < j)
    (top : 2^(j-1) ≤ t+1) (noOverflow : t+1 < 2^j)
    (zero : x 0 = 0) (run : ∀ i, i < t → move i (x i) = x (i+1))
    (up : ∀ i, i < t → x (i+1) ≤ x i + 1)
    (down : ∀ i, i < t → x i ≤ x (i+1) + 1) :
    (∃ mark, Marks (c*j^2) t move mark) ↔
    (visited x t).card ≤ c*((t+1).log2 + 1)^2 := by
  have a := (Nat.le_log2 (by omega : t+1 ≠ 0)).mpr top
  have b := (Nat.log2_lt (by omega : t+1 ≠ 0)).mpr noOverflow
  have level : j = (t+1).log2 + 1 := by omega
  rw [marks_iff zero run up down, level]

#print axioms fits
#print axioms forced
#print axioms final_budget

end SquareVisits
