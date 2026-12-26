import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A direct test of the balanced product in the plane converse.
Only the binary group identity and plane inequalities enter the score bound. -/
namespace PlaneReview
open Finset

variable {G : Type*} [Fintype G] [DecidableEq G]

/-- A set of mass at most half earns at most t on each point while
its complement loses at least t on each point. -/
private theorem offset (u z : G → ℝ) (s : Finset G) {t : ℝ} (ht : 0 ≤ t)
    (hu : ∀ i, 0 ≤ u i) (hs : 2 * ∑ i ∈ s, u i ≤ ∑ i, u i)
    (hi : ∀ i ∈ s, z i ≤ t) (ho : ∀ i ∉ s, z i ≤ -t) :
    ∑ i, u i * z i ≤ 0 := by
  have bound : (∑ i, u i * z i) ≤
      ∑ i, ((if i ∈ s then u i else 0) * (2*t) - u i * t) := by
    refine sum_le_sum fun i _ => ?_
    by_cases h : i ∈ s
    · rw [if_pos h]
      linarith only [mul_le_mul_of_nonneg_left (hi i h) (hu i)]
    · rw [if_neg h]
      linarith only [mul_le_mul_of_nonneg_left (ho i h) (hu i)]
  have filt : univ.filter (fun i => i ∈ s) = s := by ext; simp
  rw [sum_sub_distrib, ← sum_mul, ← sum_mul, ← sum_filter, filt] at bound
  linarith only [bound, mul_le_mul_of_nonneg_right hs ht]

/-- The two distinct right labels j and k contribute nonpositively
together against a quarter-balanced left vector. -/
theorem opposed [AddCommGroup G] (binary : ∀ a : G, a+a=0) (w u : G → ℝ)
    (planes : ∀ x y z : G, x ≠ y → z ≠ x → z ≠ y →
      w x + w y + w z + w (x+y+z) ≤ 4)
    (hu : ∀ i, 0 ≤ u i) (quarter : ∀ i, 4 * u i ≤ ∑ a, u a)
    {j k : G} (hne : j ≠ k) :
    (∑ i, u i * (w (i+j) - 1)) + (∑ i, u i * (w (i+k) - 1)) ≤ 0 := by
  let z := fun i : G => w (i+j) + w (i+k) - 2
  rw [← sum_add_distrib]
  have ident (i : G) :
      u i * (w (i+j)-1) + u i * (w (i+k)-1) = u i * z i := by unfold z; ring
  simp_rw [ident]
  by_cases h : ∃ a, 0 < z a
  · obtain ⟨a, ha⟩ := h
    let b := a+j+k
    have bj : b+j = a+k := by
      calc
        b+j = a+k+(j+j) := by unfold b; ac_rfl
        _ = a+k := by rw [binary, add_zero]
    have bk : b+k = a+j := by
      unfold b
      rw [add_assoc (a+j), binary, add_zero]
    have ab : a ≠ b := fun e => hne (add_left_cancel ((congrArg (· + j) e).trans bj))
    refine offset u z {a,b} ha.le hu ?_ ?_ ?_
    · rw [sum_pair ab]
      linarith only [quarter a, quarter b]
    · intro i hi
      simp only [mem_insert, mem_singleton] at hi
      rcases hi with rfl | rfl
      · exact le_rfl
      · unfold z
        rw [bj, bk, add_comm (w (a+k))]
    · intro i hi
      have ia : i ≠ a := fun e => hi (by simp [e])
      have ib : i ≠ b := fun e => hi (by simp [e])
      have eq : a+j+(a+k)+(i+j) = i+k := by
        calc
          _ = (a+a)+(j+j)+(i+k) := by ac_rfl
          _ = i+k := by rw [binary, binary, zero_add, zero_add]
      have p := planes (a+j) (a+k) (i+j) (fun e => hne (add_left_cancel e))
        (fun e => ia (add_right_cancel e)) (fun e => ib (add_right_cancel (e.trans bj.symm)))
      rw [eq] at p
      unfold z
      linarith only [p]
  · exact sum_nonpos fun i _ =>
      mul_nonpos_of_nonneg_of_nonpos (hu i) (le_of_not_gt fun e => h ⟨i,e⟩)

/-- The entire signed convolution is nonpositive, including both zero cases. -/
theorem convolution [AddCommGroup G] (binary : ∀ a : G, a+a=0) (w u v : G → ℝ)
    (planes : ∀ x y z : G, x ≠ y → z ≠ x → z ≠ y →
      w x + w y + w z + w (x+y+z) ≤ 4)
    (hu : ∀ i, 0 ≤ u i) (quarter : ∀ i, 4 * u i ≤ ∑ a, u a)
    (hv : ∀ j, 0 ≤ v j) (half : ∀ j, 2 * v j ≤ ∑ b, v b) :
    (∑ j, v j * ∑ i, u i * (w (i+j)-1)) ≤ 0 := by
  let e := fun j : G => ∑ i, u i * (w (i+j)-1)
  by_cases h : ∃ j, 0 < e j
  · obtain ⟨j,hj⟩ := h
    refine offset v e {j} hj.le hv ?_ ?_ ?_
    · rw [sum_singleton]
      exact half j
    · intro i hi
      rw [mem_singleton.mp hi]
    · intro i hi
      have ne : i ≠ j := fun eq => hi (mem_singleton.mpr eq)
      unfold e
      linarith only [opposed binary w u planes hu quarter ne]
  · exact sum_nonpos fun j _ =>
      mul_nonpos_of_nonneg_of_nonpos (hv j) (le_of_not_gt fun h' => h ⟨j,h'⟩)

/-- Apply the same local charge as in the clipping comparison to the
dominant cell after trimming it to one half. F is the original profile,
A the clipped retained profile, and C the quarter cost times the cap. -/
theorem afterTrim (w F A : G → ℝ) (j : G) (C : ℝ) (hc : 0 ≤ C)
    (hf : ∀ i, 0 ≤ F i) (ha : ∀ i, A i ≤ F i)
    (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 2)
    (charge : w j * A j ≤
      (∑ i ∈ univ.erase j, min (w j) (2-w i) * F i) + w j * C) :
    (∑ i, w i * A i) - 2 * (∑ i ∈ univ.erase j, F i) ≤ 2*C := by
  have h : (∑ i ∈ univ.erase j, (w i * A i + min (w j) (2-w i) * F i)) ≤
      ∑ i ∈ univ.erase j, 2 * F i := by
    refine sum_le_sum fun i _ => ?_
    linarith only [mul_le_mul_of_nonneg_left (ha i) (hw i).1,
      mul_le_mul_of_nonneg_right (min_le_right (w j) (2-w i)) (hf i)]
  rw [sum_add_distrib, ← mul_sum] at h
  rw [← add_sum_erase _ _ (mem_univ j)]
  linarith only [charge, h, mul_le_mul_of_nonneg_right (hw j).2 hc]

end PlaneReview

#print axioms PlaneReview.opposed
#print axioms PlaneReview.convolution
#print axioms PlaneReview.afterTrim
