import Overlap

/-! Apply the overlap estimate to lists of simultaneous equations. -/
noncomputable section
namespace AffineUnion
open SpanSource Finset MvPolynomial
open scoped Classical

variable {X : Type}

lemma abs_mean {G : Finset X} (hg : G.Nonempty) {f : X → ℝ}
    (h : ∀ x, |f x| ≤ 1) : |mean G f| ≤ 1 := by
  apply abs_le.mpr
  constructor
  · apply (mean_const hg (-1)).symm.le.trans
    exact mean_le_mean fun x _ => (abs_le.mp (h x)).1
  · apply le_trans _ (mean_const hg 1).le
    exact mean_le_mean fun x _ => (abs_le.mp (h x)).2

variable {F I : Type} [Field F] [Fintype I] {d B : ℕ}

abbrev Eqns (I F : Type) := List ((I → F) × Bool)

lemma append (s : Sign F) (a b : Eqns I F) :
    cut s (a ++ b) = cut s a * cut s b := by
  induction a with
  | nil => funext x; simp [cut]
  | cons p l ih =>
    obtain ⟨w,c⟩ := p
    funext x
    simp only [List.cons_append,cut,ih,Pi.mul_apply,mul_assoc]

def accepts (s : Sign F) (a : Fin B → Eqns I F) := hit fun i => cut s (a i)

lemma accepts_bounds (s : Sign F) (a : Fin B → Eqns I F) (x) :
    0 ≤ accepts s a x ∧ accepts s a x ≤ 1 := by
  unfold accepts hit
  split <;> norm_num

variable [Fintype F]

omit [Fintype I] in
lemma sample_abs {G : Finset (Fin d → F)} (hg : G.Nonempty)
    (P : I → MvPolynomial (Fin d) F) {f : (I → F) → ℝ}
    (h : ∀ x, |f x| ≤ 1) : |sample G P f| ≤ 1 :=
  abs_mean hg (fun _ => abs_mean univ_nonempty (fun _ => h _))

def gap (G : Finset (Fin d → F)) (P : I → MvPolynomial (Fin d) F) :
    ((I → F) → ℝ) →ₗ[ℝ] ℝ where
  toFun f := sample G P f - mean univ f
  map_add' f g := by
    simp only [sample,mean,Pi.add_apply,sum_add_distrib,add_div]
    ring
  map_smul' c f := by
    simp only [sample,mean,Pi.smul_apply,smul_eq_mul,RingHom.id_apply,
      ← mul_sum, mul_div_assoc,mul_sub]

def loss (j B : ℕ) (δ : ℝ) := (2 + 9^j * δ) / (1 + (j:ℝ)^2 * (1/(B:ℝ)))

theorem list_bound (s : Sign F) (two : (2 : F) = 0)
    {U : Finset F} {G : Finset (Fin d → F)}
    (hu : U.Nonempty) (hg : G.Nonempty) (sub : G ⊆ Fintype.piFinset fun _ => U)
    (dense : U.card ^ d ≤ 4 * G.card) {P : I → MvPolynomial (Fin d) F} {e : ℕ}
    (bound : ∀ i, (P i).totalDegree ≤ e) (indep : ∀ w, w ≠ 0 → form P w ≠ 0)
    (hb : 0 < B) (a : Fin B → Eqns I F) (j : ℕ) :
    |sample G P (accepts s a) - mean univ (accepts s a)| ≤
      loss j B (4 * (e:ℝ) / U.card) := by
  let C : ((I → F) → ℝ) → Prop := fun g => ∃ l, g = cut s l
  refine union_bound (gap G P) hb (fun i => cut s (a i)) ?_ C ?_ ?_ ?_ ?_ ?_ j
  · intro i x
    simp only [cut_indicator s two]
    split <;> simp
  · exact ⟨[],by funext x; rfl⟩
  · rintro _ ⟨l,rfl⟩ i
    exact ⟨a i ++ l,(append s (a i) l).symm⟩
  · rintro _ ⟨l,rfl⟩
    exact flatBound s hu hg sub dense bound indep l
  · change mean G (fun _ => mean (univ : Finset F) (fun _ => 1)) -
        mean (univ : Finset (I → F)) (fun _ => 1) = 0
    simp only [mean_const hg, mean_const univ_nonempty, sub_self]
  · intro g hh
    change |sample G P g - mean univ g| ≤ 2
    apply (abs_sub _ _).trans
    linarith only [sample_abs hg P hh,abs_mean univ_nonempty hh]

end AffineUnion

#print axioms AffineUnion.append
#print axioms AffineUnion.list_bound
