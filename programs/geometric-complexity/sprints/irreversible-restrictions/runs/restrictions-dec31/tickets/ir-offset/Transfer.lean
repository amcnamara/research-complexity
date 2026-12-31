import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The register T is positive only in the region where the two readings
coincide up to a known linear adjustment. All statements include ties. -/
namespace Offset

noncomputable def clip (v r : ℝ) := max (-r) (min v r)

theorem within (v r : ℝ) (hv : |v| ≤ r) : clip v r = v := by
  obtain ⟨h, k⟩ := abs_le.mp hv
  simp only [clip, min_eq_left k, max_eq_right h]

theorem idle (v : ℝ) : clip v 0 = 0 := by
  unfold clip
  rw [neg_zero, max_eq_left (min_le_right _ _)]

theorem cost (v r : ℝ) (hr : 0 ≤ r) :
    clip v r = max (v+r) 0 - max (v-r) 0 - r := by
  unfold clip
  rcases le_total v (-r) with h | h
  · rw [min_eq_left (by linarith : v ≤ r), max_eq_left h,
        max_eq_right (by linarith : v+r ≤ 0), max_eq_right (by linarith : v-r ≤ 0)]
    linarith
  rw [max_eq_left (by linarith : 0 ≤ v+r)]
  rcases le_total v r with hj | hj
  · rw [min_eq_left hj, max_eq_right h, max_eq_right (by linarith : v-r ≤ 0)]
    linarith
  · rw [min_eq_right hj, max_eq_right (by linarith : -r ≤ r),
        max_eq_left (by linarith : 0 ≤ v-r)]
    linarith

noncomputable def gap (g h d T : ℝ) :=
  g + clip (h-g+d) (max T 0) - min d (max T 0)

theorem nearGap (g h d T : ℝ) (hd : 0 ≤ d) (ht : T ≤ 0) :
    gap g h d T = g := by
  rw [gap, max_eq_right ht, idle, min_eq_right hd, add_zero, sub_zero]

theorem farGap (g h d T : ℝ) (hd : 0 ≤ d) (ht : |h-g+d| + 2*d < T) :
    gap g h d T = h := by
  have hp := abs_nonneg (h-g+d)
  rw [gap, max_eq_left (by linarith : 0 ≤ T), within _ _ (by linarith : |h-g+d| ≤ T),
    min_eq_left (by linarith : d ≤ T)]
  linarith

/-- The corrected physical output recovers the true positive part throughout
the intermediate region. No sign restriction on the original gap. -/
theorem correct (g h d T o : ℝ) (hd : 0 ≤ d) (ho : 0 < T → o = max g 0) :
    let z := max (gap g h d T) 0
    z - clip (z-o) (2 * max T 0) = max g 0 := by
  dsimp only
  rcases le_or_gt T 0 with ht | ht
  · rw [nearGap _ _ _ _ hd ht, max_eq_right ht, mul_zero, idle, sub_zero]
  rw [max_eq_left ht.le, ho ht]
  have bounds : |max (gap g h d T) 0 - max g 0| ≤ 2*T := by
    have lo : -T ≤ clip (h-g+d) T := le_max_left _ _
    have hi : clip (h-g+d) T ≤ T :=
      max_le (by linarith) (min_le_right _ _)
    have hm : 0 ≤ min d T := le_min hd ht.le
    have hu := min_le_right d T
    unfold gap
    rw [max_eq_left ht.le]
    apply abs_le.mpr
    constructor
    · have l1 := le_max_left (g + clip (h-g+d) T - min d T) 0
      have l2 := le_max_right (g + clip (h-g+d) T - min d T) 0
      rcases le_total g 0 with hg | hg
      · rw [max_eq_right hg]
        linarith
      · rw [max_eq_left hg]
        linarith
    · have l1 := le_max_left g 0
      have l2 := le_max_right g 0
      rw [sub_le_iff_le_add]
      apply max_le <;> linarith
  rw [within _ _ bounds]
  linarith

/-- The alternative output may be arbitrary outside the far region. -/
theorem select (Q T g h d : ℝ) (alt : ℝ → ℝ) (hd : 0 ≤ d)
    (hon : |h-g+d| + 2*d < T → alt (max h 0) = Q) :
    Q + clip (alt (max (gap g h d T) 0) - Q) (max (T - (|h-g+d| + 2*d)) 0) = Q := by
  rcases le_or_gt T (|h-g+d| + 2*d) with ht | ht
  · rw [max_eq_right (sub_nonpos.mpr ht), idle, add_zero]
  · rw [farGap _ _ _ _ hd ht, hon ht, sub_self, within _ _ (by
          rw [abs_zero]
          exact le_max_right _ _), add_zero]

/-- On every fixed-price line a nondecreasing response closes the omitted
interval if its left endpoint and the entire right ray are correct. -/
theorem covers (f : ℝ → ℝ) (a b L : ℝ)
    (left : ∀ s ≤ L, f s = a) (right : ∀ s, a ≤ s+b → f s = s+b)
    (mono : Monotone f) (s : ℝ) :
    f s = max a (s+b) := by
  rcases le_total a (s+b) with h | h
  · exact (right s h).trans (max_eq_right h).symm
  rw [max_eq_left h]
  rcases le_total s L with hl | hl
  · exact left s hl
  · have hi := mono (show s ≤ a-b by linarith)
    have lo := mono hl
    rw [left L le_rfl] at lo
    have eq : f (a-b) = a := by
      rw [right (a-b) (by linarith)]
      linarith
    exact le_antisymm (hi.trans eq.le) lo

end Offset

#print axioms Offset.cost
#print axioms Offset.nearGap
#print axioms Offset.farGap
#print axioms Offset.correct
#print axioms Offset.select
#print axioms Offset.covers
