import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonBox

/-- The same weak side is valid on the entire price set, including its boundary. -/
def OneSide {α : Type*} (f : α → ℝ) : Prop :=
  (∀ w, f w ≤ 0) ∨ (∀ w, 0 ≤ f w)

variable {α : Type*}

/-- A fixed branch of an inverse fold preserves the integer and sign description. -/
theorem unfoldChoice (v t f : α → ℝ)
    (h : ∃ (n : ℤ) (s : Bool), ∀ w, v w = (n : ℝ) * t w + (if s then f w else -f w))
    (a : ℤ) (reflect : Bool) :
    ∃ (b : ℤ) (u : Bool), ∀ w,
      (if reflect then (a : ℝ) * t w - v w else v w) =
        (b : ℝ) * t w + (if u then f w else -f w) := by
  obtain ⟨n, s, hv⟩ := h
  cases reflect with
  | false => exact ⟨n, s, hv⟩
  | true =>
    refine ⟨a - n, !s, ?_⟩
    intro w
    rw [hv, Int.cast_sub]
    cases s <;> simp <;> ring

/-- The last sort plus the inverse branch descriptions fixes the sign of
    every integral shift. No division by the spacing is used. -/
theorem compareShifts (t f g : α → ℝ) (n : ℤ) (s u : Bool)
    (hf : ∀ w, 0 ≤ f w ∧ 2 * f w ≤ t w)
    (hg : ∀ w, 0 ≤ g w ∧ 2 * g w ≤ t w)
    (hs : OneSide (fun w => f w - g w)) :
    OneSide (fun w => (n : ℝ) * t w + (if s then f w else -f w) -
      (if u then g w else -g w)) := by
  rcases lt_trichotomy n 0 with hn | hn | hn
  · left
    intro w
    obtain ⟨a, b⟩ := hf w
    obtain ⟨c, d⟩ := hg w
    have he : n ≤ -1 := by omega
    have hh : (n : ℝ) ≤ -1 := by exact_mod_cast he
    have hl := mul_le_mul_of_nonneg_right hh (show 0 ≤ t w by linarith)
    cases s <;> cases u <;> simp only [Bool.false_eq_true, if_false, if_true] <;> linarith
  · subst n
    cases s <;> cases u
    · rcases hs with hl | hr
      · right
        intro w
        simp
        have h : f w - g w ≤ 0 := hl w
        linarith
      · left
        intro w
        simp
        have h : 0 ≤ f w - g w := hr w
        linarith
    · left
      intro w
      simp
      linarith [(hf w).1, (hg w).1]
    · right
      intro w
      simp
      linarith [(hf w).1, (hg w).1]
    · simpa using hs
  · right
    intro w
    obtain ⟨a, b⟩ := hf w
    obtain ⟨c, d⟩ := hg w
    have he : 1 ≤ n := by omega
    have hh : (1 : ℝ) ≤ n := by exact_mod_cast he
    have hl := mul_le_mul_of_nonneg_right hh (show 0 ≤ t w by linarith)
    cases s <;> cases u <;> simp only [Bool.false_eq_true, if_false, if_true] <;> linarith

/-- Score comparisons with the one-entry deletion and addition separate
    every selected price from every omitted price on its diagonal. -/
theorem prefixGap (inside outside kγ γ margin score : ℝ)
    (small : 2 * margin < γ)
    (del : score - kγ + inside - margin ≤ score)
    (add : score + kγ + γ - outside - margin ≤ score) :
    inside < outside := by
  linarith

#print axioms unfoldChoice
#print axioms compareShifts
#print axioms prefixGap

end CommonBox
