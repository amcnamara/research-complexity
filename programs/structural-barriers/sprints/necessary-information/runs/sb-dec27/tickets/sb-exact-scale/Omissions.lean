import Masks

/-! Two independent views. Restrict each derivative to an omitted bit.
The coefficient array is invariant under flipping every doubly omitted bit. -/
noncomputable section
namespace Padding
open Finset

variable {I : Type} [Fintype I] [DecidableEq I]

def omitDiff (d : Cube I → ℝ) (D : Cube I) (i : I) (B : Cube I) :=
  if B i then 0 else diff d i (cut D B)

theorem double (d : Cube I → ℝ) (D : Cube I) (i : I) :
    2 * avg (omitDiff d D i) = effect d D i := by
  have h (B : Cube I) (b : Bool) :
      setBit (cut D (flip i B)) i b = setBit (cut D B) i b := by
    funext j
    by_cases hj : j = i <;> simp [setBit,cut,flip,hj]
  have point (B : Cube I) :
      omitDiff d D i B + omitDiff d D i (flip i B) = diff d i (cut D B) := by
    cases e : B i <;> simp [omitDiff, diff, h, e]
  rw [← pair i]
  simp only [point, effect]

def term (d : Cube I → ℝ) (B C : Cube I) (i : I) (D : Cube I) :=
  sign i D * (omitDiff d D i B * omitDiff d D i C)

theorem squares (d : Cube I → ℝ) (D : Cube I) (i : I) :
    sign i D * (effect d D i)^2 =
      4 * avg (fun B => avg (fun C => term d B C i D)) := by
  unfold term
  simp only [scale, times]
  rw [← double]
  ring

def outside (d : Cube I → ℝ) (D : Cube I) :=
  ∑ i, if D i then 0 else (effect d D i)^2

/-- The selected decoder may depend on the whole D. -/
theorem omitted_bound (d : Cube I → ℝ) (hd : ∀ x, |d x| ≤ 1) (D : Cube I) :
    outside d D ≤ 4 + 4 * avg (fun B => avg (fun C => ∑ i, term d B C i D)) := by
  have eq : outside d D = inside d D + ∑ i, sign i D * (effect d D i)^2 := by
    unfold inside outside
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    cases h : D i <;> simp [sign, h]
  have change : (∑ i, sign i D * (effect d D i)^2) =
      4 * avg (fun B => avg (fun C => ∑ i, term d B C i D)) := by
    simp_rw [squares, series univ (fun i C => term d _ C i D)]
    rw [series univ (fun i B => avg (fun C => term d B C i D)), mul_sum]
  rw [eq, change]
  exact add_le_add_right (inside_le d hd D) _

omit [Fintype I] in
lemma omit_le (d : Cube I → ℝ) (hd : ∀ x, |d x| ≤ 1) (D : Cube I)
    (i : I) (B : Cube I) : |omitDiff d D i B| ≤ 2 := by
  unfold omitDiff
  split
  · norm_num
  · unfold diff
    exact (abs_sub _ _).trans ((add_le_add (hd _) (hd _)).trans (by norm_num))

omit [Fintype I] in
theorem term_le (d : Cube I → ℝ) (hd : ∀ x, |d x| ≤ 1) (B C : Cube I)
    (i : I) (D : Cube I) : |term d B C i D| ≤ 4 := by
  have hs : |sign i D| = 1 := by cases h : D i <;> norm_num [sign,h]
  rw [term, abs_mul, hs, one_mul, abs_mul]
  exact (mul_le_mul (omit_le d hd D i B) (omit_le d hd D i C) (abs_nonneg _) (by norm_num)).trans
    (by norm_num)

omit [Fintype I] in
lemma unchanged (B : Cube I) (i : I) (hi : B i = false) (D : Cube I) :
    cut (flip i D) B = cut D B := by
  funext j
  by_cases hj : j = i <;> simp [cut, flip, hj, hi]

omit [Fintype I] in
/-- An involution negates the i-th term and fixes every other term.
When i was seen its term is zero, so the identity involution suffices. -/
theorem reflect (d : Cube I → ℝ) (B C : Cube I) (i : I) :
    ∃ e : Equiv.Perm (Cube I), (∀ D, term d B C i (e D) = -term d B C i D) ∧
      ∀ j, j ≠ i → ∀ D, term d B C j (e D) = term d B C j D := by
  by_cases h : B i = false ∧ C i = false
  · have hh : Function.Involutive (flip i) := by
      intro x
      funext j
      by_cases ht : j = i <;> simp [flip, ht]
    refine ⟨hh.toPerm, ?_, ?_⟩
    · intro D
      change term d B C i (flip i D) = _
      simp only [term, sign_flip, omitDiff, unchanged B i h.1, unchanged C i h.2, neg_mul]
    · intro j hij D
      change term d B C j (flip i D) = _
      simp only [term, sign, flip_other hij, omitDiff, unchanged B i h.1, unchanged C i h.2]
  · refine ⟨Equiv.refl _, fun D => ?_, fun _ _ _ => rfl⟩
    cases e : B i <;> cases f : C i <;> simp [e, f, term, omitDiff] at h ⊢

#print axioms omitted_bound
#print axioms reflect
end Padding
