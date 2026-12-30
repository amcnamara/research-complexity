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

/-- Envelope of the three points over a prepared subset after the common
    height and array terms are removed. The low and high tags are l and h. -/
theorem clipTag (l u h μ δ : ℝ) (hl : l ≤ u) (hh : u ≤ h) (hd : 0 ≤ δ) :
    let η := max (-δ) (min δ μ)
    max (μ*u) (max (μ*l - δ*(u-l)) (μ*h - δ*(h-u))) =
      η*u + min 0 (μ-η)*l + max 0 (μ-η)*h := by
  dsimp only
  rcases le_total μ (-δ) with hlo | hlo
  · have ha := mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hlo)
    have hb := mul_nonneg (sub_nonneg.mpr hh) (show 0 ≤ δ - μ by linarith)
    have h1 : μ*u ≤ μ*l - δ*(u-l) := by linarith
    have h2 : μ*h - δ*(h-u) ≤ μ*l - δ*(u-l) := by linarith
    rw [min_eq_right (show μ ≤ δ by linarith), max_eq_left hlo,
      min_eq_right (sub_nonpos.mpr hlo), max_eq_left (sub_nonpos.mpr hlo),
      max_eq_left h2, max_eq_right h1]
    ring
  rcases le_total μ δ with hmid | hhi
  · have ha := mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hlo)
    have hb := mul_nonneg (sub_nonneg.mpr hh) (sub_nonneg.mpr hmid)
    have h1 : μ*l - δ*(u-l) ≤ μ*u := by linarith
    have h2 : μ*h - δ*(h-u) ≤ μ*u := by linarith
    rw [min_eq_right hmid, max_eq_right hlo, max_eq_left (max_le h1 h2)]
    simp
  · have ha := mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hlo)
    have hb := mul_nonneg (sub_nonneg.mpr hh) (sub_nonneg.mpr hhi)
    have h1 : μ*u ≤ μ*h - δ*(h-u) := by linarith
    have h2 : μ*l - δ*(u-l) ≤ μ*h - δ*(h-u) := by linarith
    rw [min_eq_left hhi, max_eq_right (show -δ ≤ δ by linarith),
      min_eq_left (sub_nonneg.mpr hhi), max_eq_right (sub_nonneg.mpr hhi),
      max_eq_right h2, max_eq_right h1]
    ring

#print axioms clipTag
#print axioms unfoldChoice
#print axioms compareShifts
#print axioms prefixGap

end CommonBox
