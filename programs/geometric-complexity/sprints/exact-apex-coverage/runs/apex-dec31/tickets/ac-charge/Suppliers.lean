import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace StableSuppliers

def F (m u v : ℝ) := max 0 (u+v - m*|u-v|)
def err (u v f : ℝ) := |f + F 3 u v| + (F 3 u v - F 4 u v)
def lhs (u v f : ℝ) :=
  4 * max (f+4*(u+v)) (max (f+6*max u v) (6*max u v))
def rhs (u v f : ℝ) :=
  2*f + 4*|u-v| + |5*u-3*v| + |5*v-3*u| + 12*(u+v)

theorem defect (u v : ℝ) :
    F 3 u v - F 4 u v = min |u-v| (F 3 u v) := by
  have h := abs_nonneg (u-v)
  unfold F
  rcases le_total 0 (u+v - 4*|u-v|) with hs | hs
  · rw [max_eq_right hs, max_eq_right (by linarith : 0 ≤ u+v - 3*|u-v|),
        min_eq_left (by linarith : |u-v| ≤ u+v - 3*|u-v|)]
    ring
  · rw [max_eq_left hs, min_eq_right (max_le h (by linarith))]
    ring

theorem nonneg (u v f : ℝ) : 0 ≤ err u v f := by
  rw [err, defect]
  exact add_nonneg (abs_nonneg _) (le_min (abs_nonneg _) (le_max_left _ _))

theorem distance (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    |5*u-3*v| + |5*v-3*u| = 2 * max (u+v) (4*|u-v|) := by
  rcases le_total u v with h | h
  · rw [abs_of_nonpos (by linarith : u-v ≤ 0), abs_of_nonneg (by linarith : 0 ≤ 5*v-3*u)]
    rcases le_total 0 (5*u-3*v) with h' | h'
    · rw [abs_of_nonneg h', max_eq_left (by linarith)]
      ring
    · rw [abs_of_nonpos h', max_eq_right (by linarith)]
      ring
  · rw [abs_of_nonneg (by linarith : 0 ≤ u-v), abs_of_nonneg (by linarith : 0 ≤ 5*u-3*v)]
    rcases le_total 0 (5*v-3*u) with h' | h'
    · rw [abs_of_nonneg h', max_eq_left (by linarith)]
      ring
    · rw [abs_of_nonpos h', max_eq_right (by linarith)]
      ring

theorem threshold (m u v : ℝ) :
    max (u+v) (m*|u-v|) = F m u v + m*|u-v| := by
  unfold F
  rcases le_total (u+v) (m*|u-v|) with h | h
  · rw [max_eq_right h, max_eq_left (by linarith)]
    ring
  · rw [max_eq_left h, max_eq_right (by linarith)]
    ring

theorem contribution (u v f : ℝ) :
    max (f+4*(u+v)) (max (f+6*max u v) (6*max u v)) =
    max (f + F 3 u v) 0 + 3*|u-v| + 3*(u+v) := by
  have m : 6 * max u v = 3*|u-v| + 3*(u+v) := by
    rcases le_total u v with h | h
    · rw [max_eq_right h, abs_of_nonpos (by linarith)]
      ring
    · rw [max_eq_left h, abs_of_nonneg (by linarith)]
      ring
  have e : max (f+4*(u+v)) (f+6*max u v) =
      f + max (u+v) (3*|u-v|) + 3*(u+v) := by
    rw [m]
    rcases le_total (u+v) (3*|u-v|) with h | h
    · rw [max_eq_right h, max_eq_right (by linarith)]
      ring
    · rw [max_eq_left h, max_eq_left (by linarith)]
      ring
  rw [← max_assoc, e, m, threshold]
  rcases le_total (f+F 3 u v) 0 with h | h
  · rw [max_eq_right h, max_eq_right (by linarith)]
    ring
  · rw [max_eq_left h, max_eq_left (by linarith)]
    ring

theorem paying (u v f : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    lhs u v f - rhs u v f = 2 * err u v f := by
  unfold lhs rhs err
  rw [contribution, show 2*f + 4*|u-v| + |5*u-3*v| + |5*v-3*u| =
      2*f + 4*|u-v| + (|5*u-3*v| + |5*v-3*u|) by ring,
      distance u v hu hv, threshold]
  rcases le_total (f + F 3 u v) 0 with h | h
  · rw [max_eq_right h, abs_of_nonpos h]
    ring
  · rw [max_eq_left h, abs_of_nonneg h]
    ring

theorem pieces {u v f E : ℝ} (h : err u v f ≤ E) :
    |f+F 3 u v| ≤ E ∧ (|u-v| ≤ E ∨ F 3 u v ≤ E) := by
  rw [err, defect] at h
  have hn : 0 ≤ min |u-v| (F 3 u v) := le_min (abs_nonneg _) (le_max_left _ _)
  exact ⟨by linarith, min_le_iff.mp (by linarith [abs_nonneg (f+F 3 u v)])⟩

theorem member {u z E f : ℝ} (he : err u z f ≤ E) (hs : 16*E < z)
    (h : |u-z| ≤ z/4) : |u-z| ≤ E ∧ |u-z| < z/4 := by
  have hl := (abs_le.mp h).1
  have hm : |u-z| ≤ E := (pieces he).2.resolve_right (by
    unfold F
    have := le_max_right 0 (u+z-3*|u-z|)
    linarith [nonneg u z f])
  exact ⟨hm, by linarith [nonneg u z f]⟩

theorem internal {u v z E f : ℝ} (he : err u v f ≤ E)
    (hu : |u-z| ≤ E) (hv : |v-z| ≤ E) :
    f ≤ -2*z + 9*E := by
  obtain ⟨ul,ur⟩ := abs_le.mp hu
  obtain ⟨vl,vr⟩ := abs_le.mp hv
  have hd : |u-v| ≤ 2*E := abs_le.mpr ⟨by linarith,by linarith⟩
  have ha := (abs_le.mp (pieces he).1).2
  unfold F at ha
  linarith [le_max_right 0 (u+v-3*|u-v|)]

theorem external {u v z E f : ℝ} (he : err u v f ≤ E) (hs : 16*E < z)
    (hu : |u-z| ≤ E) (hv : z/4 < |v-z|) : |f| ≤ 2*E := by
  have hd : ¬ |u-v| ≤ E := by
    intro h
    obtain ⟨ul,ur⟩ := abs_le.mp hu
    obtain ⟨vl,vr⟩ := abs_le.mp h
    exact (not_le_of_gt hv) (abs_le.mpr ⟨by linarith,by linarith⟩)
  have hm := (pieces he).2.resolve_left hd
  have hz : 0 ≤ F 3 u v := le_max_left _ _
  obtain ⟨l,r⟩ := abs_le.mp (pieces he).1
  exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms defect
#print axioms nonneg
#print axioms distance
#print axioms threshold
#print axioms contribution
#print axioms paying
#print axioms pieces
#print axioms member
#print axioms internal
#print axioms external

end StableSuppliers
