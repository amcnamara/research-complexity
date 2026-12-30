import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedPrice

noncomputable def edge (z a b : ℝ) := max (z+a+b) 0 - max a 0 - max b 0

theorem magnitude {h z a b : ℝ} (ha : |a| ≤ h) (hb : |b| ≤ h) :
    |edge z a b| ≤ h+|z| := by
  unfold edge
  have h0 := abs_nonneg z
  have h1 := le_abs_self z
  have h2 := neg_le_abs z
  have h3 : 0 ≤ h := le_trans (abs_nonneg _) ha
  obtain ⟨a1,a2⟩ := abs_le.mp ha
  obtain ⟨b1,b2⟩ := abs_le.mp hb
  apply abs_le.mpr
  constructor <;>
    rcases le_total 0 a with ha'|ha' <;>
    rcases le_total 0 b with hb'|hb' <;>
    rcases le_total 0 (z+a+b) with hz|hz <;>
    simp only [max_def] <;> split_ifs <;> linarith

/-- For a selected bit its signal is nonnegative, otherwise nonpositive. -/
def aligned (r b : ℝ) : Prop := (r = 0 ∧ b ≤ 0) ∨ (r = 1 ∧ 0 ≤ b)

/-- With one saturated signal, the edge pays its exact binary price. -/
theorem saturated {h z a b q r : ℝ} (hz : |z| ≤ h)
    (hq : (q = 0 ∧ a = -h) ∨ (q = 1 ∧ a = h)) (hr : aligned r b) :
    (q+r-1)*edge z a b = q*r*z := by
  have h0 : 0 ≤ h := le_trans (abs_nonneg _) hz
  obtain ⟨z1,z2⟩ := abs_le.mp hz
  rcases hq with ⟨rfl,rfl⟩|⟨rfl,rfl⟩ <;> rcases hr with ⟨rfl,hb⟩|⟨rfl,hb⟩
  · unfold edge
    rw [max_eq_right (by linarith : z + -h + b ≤ 0),
        max_eq_right (neg_nonpos.mpr h0), max_eq_right hb]
    ring
  · ring
  · ring
  · unfold edge
    rw [max_eq_left (by linarith : 0 ≤ z + a + b), max_eq_left h0, max_eq_left hb]
    ring

/-- An incorrect product cannot raise the score by more than the absolute price. -/
theorem edge_upper {z a b q r : ℝ} (hq : aligned q a) (hr : aligned r b) :
    (q+r-1)*edge z a b ≤ |z| := by
  have h0 := abs_nonneg z
  have h1 := le_abs_self z
  rcases hq with ⟨rfl,ha⟩|⟨rfl,ha⟩ <;> rcases hr with ⟨rfl,hb⟩|⟨rfl,hb⟩
  · unfold edge
    rw [max_eq_right ha, max_eq_right hb]
    linarith [le_max_right (z+a+b) 0]
  · simp
  · simp
  · unfold edge
    rw [max_eq_left ha, max_eq_left hb]
    rcases le_total (z+a+b) 0 with h|h
    · rw [max_eq_right h]
      linarith
    · rw [max_eq_left h]
      linarith

#print axioms magnitude
#print axioms saturated
#print axioms edge_upper
end MixedPrice
