import Entropy
import Mathlib.Algebra.Module.BigOperators

/-! An attained optimum gives factors on the selected columns. Parametrize
the affine space of the lift's free equations before applying the result. -/

namespace DisjointCheck

open Finset
noncomputable section

variable {I B : Type} [Fintype B]

private def test (v p : B → ℝ) := ∑ j, v j * p j

private lemma combine (p v w : B → ℝ) (a b : ℝ) :
    test (fun j => a*v j+b*w j) p = a*test v p+b*test w p := by
  simp only [test, Finset.mul_sum, ← Finset.sum_add_distrib, add_mul, mul_assoc]

private lemma residual (f t : B → ℝ) (C : (B → ℝ) → Prop)
    (closed : ∀ v w, C v → C w → ∀ a b : ℝ, 0 ≤ a → 0 ≤ b →
      C (fun j => a*v j+b*w j))
    (strict : ∃ v, C v ∧ 0 < test v f)
    (bound : ∀ v, C v → 0 ≤ test v f → 0 ≤ test v t) :
    ∃ r : ℝ, 0 ≤ r ∧ ∀ v, C v → r*test v f ≤ test v t := by
  let S : Set ℝ := {r | ∃ w, C w ∧ 0 < test w f ∧ r = test w t / test w f}
  obtain ⟨w, hw, pw⟩ := strict
  have ne : S.Nonempty := ⟨_, w, hw, pw, rfl⟩
  have low : ∀ r ∈ S, 0 ≤ r := by
    rintro _ ⟨y, hy, py, rfl⟩
    exact div_nonneg (bound y hy py.le) py.le
  refine ⟨sInf S, le_csInf ne low, ?_⟩
  intro v hv
  rcases lt_trichotomy (test v f) 0 with neg | z | pos
  · have h : test v t / test v f ≤ sInf S := by
      apply le_csInf ne
      rintro _ ⟨y, hy, py, rfl⟩
      have hc := closed v y hv hy (test y f) (-(test v f)) py.le (neg_nonneg.mpr neg.le)
      have h := bound _ hc (by rw [combine]; exact le_of_eq (by ring))
      rw [combine] at h
      rw [le_div_iff₀ py, div_mul_eq_mul_div, div_le_iff_of_neg neg]
      linarith only [h]
    exact (div_le_iff_of_neg neg).mp h
  · simpa only [z, mul_zero] using bound v hv z.ge
  · exact (le_div_iff₀ pos).mp (csInf_le (show BddBelow S from ⟨0, low⟩)
      (show test v t / test v f ∈ S from ⟨v, hv, pos, rfl⟩))

/-- A finite cone with a common strict direction, tested against every
signed combination of the selected columns. -/
private theorem cone (s : Finset I) (F : I → B → ℝ) (t : B → ℝ)
    (strict : ∀ i ∈ s, 0 < test (fun _ => 1) (F i))
    (bound : ∀ v, (∀ i ∈ s, 0 ≤ test v (F i)) → 0 ≤ test v t) :
    ∃ m : I → ℝ, (∀ i, 0 ≤ m i) ∧ ∀ j, t j = ∑ i ∈ s, m i * F i j := by
  classical
  induction s using Finset.induction_on generalizing t with
  | empty =>
    refine ⟨fun _ => 0, fun _ => le_rfl, ?_⟩
    intro j
    have h (a : ℝ) := bound (fun l => if l = j then a else 0) (by simp)
    simp [test, ite_mul] at h
    simpa using le_antisymm (show t j ≤ 0 by linarith [h (-1)]) (show 0 ≤ t j by linarith [h 1])
  | @insert i s hi ih =>
    let C := fun v => ∀ l ∈ s, 0 ≤ test v (F l)
    have closed : ∀ v w, C v → C w → ∀ a b : ℝ, 0 ≤ a → 0 ≤ b →
        C (fun j => a*v j+b*w j) := by
      intro v w hv hw a b ha hb l hl
      rw [combine]
      exact add_nonneg (mul_nonneg ha (hv l hl)) (mul_nonneg hb (hw l hl))
    have strict' (l) (hl : l ∈ s) := strict l (Finset.mem_insert_of_mem hl)
    have le (v) (hv : C v) (hi' : 0 ≤ test v (F i)) : 0 ≤ test v t := by
      apply bound
      intro l hl
      rcases Finset.mem_insert.mp hl with rfl | h
      · exact hi'
      · exact hv l h
    obtain ⟨r,hr,rem⟩ := residual (F i) t C closed
      ⟨_, fun l hl => (strict' l hl).le, strict i (Finset.mem_insert_self ..)⟩ le
    obtain ⟨m,hm,e⟩ := ih (fun j => t j - r * F i j) strict' (by
      intro v hv
      have h := rem v hv
      simp only [test, mul_sub, Finset.sum_sub_distrib, mul_left_comm (v _) r,
        ← Finset.mul_sum]
      exact sub_nonneg.mpr h)
    refine ⟨fun l => if l = i then r else m l, ?_, ?_⟩
    · intro l
      dsimp only
      split
      · exact hr
      · exact hm l
    intro j
    simp only [Finset.sum_insert hi, if_true]
    have eq : ∑ l ∈ s, (if l = i then r else m l)*F l j = ∑ l ∈ s, m l * F l j := by
      apply Finset.sum_congr rfl
      intro l hl
      rw [if_neg (show l ≠ i by rintro rfl; exact hi hl)]
    rw [eq, ← e]
    ring

private lemma stepSize (s : Finset I) (v r : I → ℝ) (nn : ∀ i, 0 ≤ r i)
    (active : ∀ i, r i = 0 → v i ≤ 0) :
    ∃ a : ℝ, 0 < a ∧ ∀ i ∈ s, a*v i ≤ r i := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨1, one_pos, by simp⟩
  | @insert i s _ ih =>
    obtain ⟨a,ha,h⟩ := ih
    have : ∃ b : ℝ, 0 < b ∧ b*v i ≤ r i := by
      rcases le_or_gt (v i) 0 with hn | hp
      · exact ⟨1, one_pos, by simpa using hn.trans (nn i)⟩
      have p : 0 < r i := (nn i).lt_of_ne fun e => not_le.mpr hp (active i e.symm)
      exact ⟨_, div_pos p hp, (div_mul_cancel₀ _ hp.ne').le⟩
    obtain ⟨b,hb,h'⟩ := this
    refine ⟨min a b, lt_min ha hb, ?_⟩
    intro l hl
    rcases le_or_gt (v l) 0 with hn | hp
    · exact (mul_nonpos_of_nonneg_of_nonpos (lt_min ha hb).le hn).trans (nn l)
    rcases Finset.mem_insert.mp hl with rfl | hs
    · exact (mul_le_mul_of_nonneg_right (min_le_right ..) hp.le).trans h'
    · exact (mul_le_mul_of_nonneg_right (min_le_left ..) hp.le).trans (h l hs)

variable {E : Type} [AddCommGroup E] [Module ℝ E] [Fintype I]

/-- Only feasibility, actual attainment and optimality for the displayed
inequalities are needed. Neither bounded fibers nor lift vertices are assumed. -/
theorem support (F : I → E →ₗ[ℝ] ℝ) (g : I → ℝ) (y : B → E) (z : E) (w : E →ₗ[ℝ] ℝ)
    (cols : ∀ i j, F i (y j) ≤ g i) (opt : ∀ i, F i z ≤ g i)
    (best : ∀ x, (∀ i, F i x ≤ g i) → w x ≤ w z) :
    ∃ m : I → ℝ, (∀ i, 0 ≤ m i) ∧
      ∀ j, w z - w (y j) = ∑ i, m i * (g i - F i (y j)) := by
  classical
  let P := fun i j => g i - F i (y j)
  let S := Finset.univ.filter fun i => F i z = g i ∧ ∃ j, 0 < P i j
  have nn (i j) : 0 ≤ P i j := sub_nonneg.mpr (cols i j)
  have strict : ∀ i ∈ S, 0 < test (fun _ => 1) (P i) := by
    intro i hi
    obtain ⟨j,hj⟩ := (Finset.mem_filter.mp hi).2.2
    simp only [test, one_mul]
    exact Finset.sum_pos' (fun l _ => nn i l) ⟨j, Finset.mem_univ _, hj⟩
  let t := fun j => w z - w (y j)
  have bound : ∀ v, (∀ i ∈ S, 0 ≤ test v (P i)) → 0 ≤ test v t := by
    intro v h
    let d := ∑ j, v j • (y j - z)
    have eval (f : E →ₗ[ℝ] ℝ) : f d = -test v (fun j => f z - f (y j)) := by
      simp only [d, map_sum, map_smul, map_sub, smul_eq_mul, test, ← Finset.sum_neg_distrib]
      apply Finset.sum_congr rfl
      intro j _
      ring
    have dir (i) (tight : g i - F i z = 0) : F i d ≤ 0 := by
      have hz := (sub_eq_zero.mp tight).symm
      rw [eval, hz, neg_nonpos]
      change 0 ≤ test v (P i)
      by_cases hi : ∃ j, 0 < P i j
      · exact h i (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hz, hi⟩)
      push_neg at hi
      have e (j) := le_antisymm (hi j) (nn i j)
      simp [test, e]
    obtain ⟨a,ha,step⟩ := stepSize Finset.univ (fun i => F i d) (fun i => g i - F i z)
      (fun i => sub_nonneg.mpr (opt i)) dir
    have f := best (z + a • d) (by
      intro i
      rw [map_add, map_smul, smul_eq_mul]
      linarith only [step i (Finset.mem_univ _)])
    rw [map_add, map_smul, smul_eq_mul, eval] at f
    apply nonneg_of_mul_nonneg_right _ ha
    unfold t
    linarith only [f]
  obtain ⟨m,hm,e⟩ := cone S P t strict bound
  refine ⟨fun i => if i ∈ S then m i else 0, ?_, ?_⟩
  · intro i
    dsimp only
    split
    · exact hm i
    · exact le_rfl
  intro j
  change t j = _
  rw [e]
  simp only [ite_mul, zero_mul, ← Finset.sum_filter, Finset.filter_mem_eq_inter,
    Finset.univ_inter, P]

#print axioms support

/-- End to end from b inequalities per group. E j parametrizes the
solutions of the free equations. The affine constant cancels and the
price w already includes division by the positive row scale. Pick any
group and the zero objective for the unused empty mask. -/
theorem lifted {k L b : ℕ} {ρ : ℝ} (hr : 1 ≤ ρ)
    (V : Fin L → Type) [∀ j, AddCommGroup (V j)] [∀ j, Module ℝ (V j)]
    (F : ∀ j, Fin b → V j →ₗ[ℝ] ℝ) (g : Fin L → Fin b → ℝ)
    (y : ∀ j, Mask k → V j) (grp : Mask k → Fin L)
    (w : ∀ A, V (grp A) →ₗ[ℝ] ℝ) (z : ∀ A, V (grp A)) (shift : Mask k → ℝ)
    (cols : ∀ j i B, F j i (y j B) ≤ g j i)
    (opt : ∀ A i, F (grp A) i (z A) ≤ g (grp A) i)
    (best : ∀ A x, (∀ i, F (grp A) i x ≤ g (grp A) i) → w A x ≤ w A (z A))
    (lo : ∀ A, 0 ≤ shift A) (hi : ∀ A, shift A ≤ ρ-1)
    (disj : ∀ A B, A ≠ (fun _ => false) → hits A B = 0 →
      w A (z A) - w A (y (grp A) B) = 1 + shift A)
    (once : ∀ A B, A ≠ (fun _ => false) → hits A B = 1 →
      w A (z A) - w A (y (grp A) B) = shift A) :
    (k:ℝ)/(8*ρ) ≤ Real.log ((L:ℝ)*b+1) ∧
    (2:ℝ) ^ ((k:ℝ)/(8*ρ)) ≤ (L:ℝ)*b+1 := by
  have fac := fun A => support (F (grp A)) (g (grp A)) (y (grp A)) (z A)
    (w A) (cols (grp A)) (opt A) (best A)
  choose f hf hf' using fac
  let T : Groups k L b ρ :=
    { grp := grp
      shift := shift
      f := f
      g := fun j B i => g j i - F j i (y j B)
      fnn := hf
      gnn := fun j B i => sub_nonneg.mpr (cols j i B)
      low := lo
      high := hi
      disj := fun A B ne d => (hf' A B).symm.trans (disj A B ne d)
      once := fun A B ne d => (hf' A B).symm.trans (once A B ne d) }
  exact ⟨T.log_width, T.grouped hr⟩

#print axioms lifted

end
end DisjointCheck
