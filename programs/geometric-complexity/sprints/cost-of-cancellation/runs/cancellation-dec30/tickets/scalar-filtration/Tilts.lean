import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Two oppositely tilted prices per face. We work with their affine slacks,
after the exposing normal has been multiplied by the coefficient for that sign.
The geometric choice of those normals and of the face centers is external.
-/

namespace ScalarFiltration

variable {F X : Type*}

structure Data (F X : Type*) where
  onFace : F → X → Prop
  sub : F → F → Prop
  center : F → X
  w : X → ℝ
  lo : F → ℝ
  hi : F → ℝ
  time : F → ℝ
  normal : F → Bool → X → ℝ

def Data.part (d : Data F X) (f : F) (plus : Bool) (x : X) : ℝ :=
  if plus then d.w x - d.lo f else d.hi f - d.w x

noncomputable def Data.cost (d : Data F X) (f : F) (plus : Bool) (x : X) : ℝ :=
  d.normal f plus x + d.time f * d.part f plus x / d.part f plus (d.center f)

/-- The maximum on face g of the pointwise minimum of the price slacks is
    attained at its center and is exactly the assigned time. -/
def Peak (d : Data F X) (g : F) : Prop :=
  d.onFace g (d.center g) ∧
  (∀ f b, d.time g ≤ d.cost f b (d.center g)) ∧
  (∀ x, d.onFace g x → ∃ f b, d.cost f b x ≤ d.time g)

theorem realize (d : Data F X) (η : ℝ)
    (center_mem : ∀ f, d.onFace f (d.center f))
    (normal_zero : ∀ f b x, d.onFace f x → d.normal f b x = 0)
    (normal_pos : ∀ f b x, 0 ≤ d.normal f b x)
    (times : ∀ f, 0 ≤ d.time f)
    (parts : ∀ f b, 0 < d.part f b (d.center f))
    (inside : ∀ g f b, d.sub g f → 0 ≤ d.part f b (d.center g))
    (margin : ∀ g f b, d.sub g f → g ≠ f → 0 < d.time g →
      η * d.part f b (d.center f) ≤ d.part f b (d.center g))
    (spacing : ∀ g f, d.sub g f → g ≠ f → d.time g ≤ η * d.time f)
    (outside : ∀ g f b, ¬ d.sub g f →
      d.time g + |d.time f * d.part f b (d.center g) / d.part f b (d.center f)|
        ≤ d.normal f b (d.center g))
    (g : F) : Peak d g := by
  refine ⟨center_mem g, ?_, ?_⟩
  · intro f b
    unfold Data.cost
    by_cases sub : d.sub g f
    · apply le_add_of_nonneg_of_le (normal_pos _ _ _)
      apply (le_div_iff₀ (parts f b)).mpr
      by_cases eq : g = f
      · subst g
        exact le_rfl
      by_cases ht : 0 < d.time g
      · calc
          _ ≤ η * d.time f * d.part f b (d.center f) :=
            mul_le_mul_of_nonneg_right (spacing g f sub eq) (parts f b).le
          _ = d.time f * (η * d.part f b (d.center f)) := by ring
          _ ≤ _ := mul_le_mul_of_nonneg_left (margin g f b sub eq ht) (times f)
      · rw [le_antisymm (le_of_not_gt ht) (times g), zero_mul]
        exact mul_nonneg (times f) (inside g f b sub)
    · have h := outside g f b sub
      have ha := neg_le_abs (d.time f * d.part f b (d.center g) /
        d.part f b (d.center f))
      linarith only [h, ha]
  · intro x hx
    have choose : ∃ b, d.part g b x ≤ d.part g b (d.center g) := by
      rcases le_total (d.w x) (d.w (d.center g)) with h | h
      · exact ⟨true, sub_le_sub_right h _⟩
      · exact ⟨false, sub_le_sub_left h _⟩
    obtain ⟨b, hb⟩ := choose
    refine ⟨g, b, ?_⟩
    unfold Data.cost
    rw [normal_zero g b x hx, zero_add]
    exact (div_le_iff₀ (parts g b)).mpr (mul_le_mul_of_nonneg_left hb (times g))

#print axioms realize

end ScalarFiltration
