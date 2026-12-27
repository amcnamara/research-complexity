import Flats

/-! Average over a fixed law before choosing the outside word. -/

noncomputable section
namespace SpanSource
open Finset MvPolynomial
open scoped Classical

variable {X Ω : Type} [Fintype Ω]

def mix (p : Ω → ℝ) (A : Ω → X → ℝ) (x : X) := ∑ o, p o * A o x

theorem mean_mix (p : Ω → ℝ) (A : Ω → X → ℝ) (G : Finset X) :
    mean G (mix p A) = ∑ o, p o * mean G (A o) := by
  simp only [mean,mix]
  rw [sum_comm, sum_div]
  simp only [← mul_sum, mul_div_assoc]

theorem mean_le_mean {G : Finset X} {f g : X → ℝ}
    (h : ∀ x ∈ G, f x ≤ g x) : mean G f ≤ mean G g :=
  div_le_div_of_nonneg_right (sum_le_sum h) (by positivity)

theorem weighted_le {p : Ω → ℝ} (pos : ∀ o, 0 ≤ p o) (tot : ∑ o, p o = 1)
    {f g : Ω → ℝ} {δ : ℝ} (h : ∀ o, f o ≤ g o + δ) :
    ∑ o, p o * f o ≤ (∑ o, p o * g o) + δ := by
  have h' := sum_le_sum (s := univ) (fun o _ => mul_le_mul_of_nonneg_left (h o) (pos o))
  simpa only [mul_add,sum_add_distrib, ← sum_mul,tot, one_mul] using h'

omit [Fintype Ω] in
theorem remove_catalogue [Fintype X] (Y : Finset X) (small : Y.card < Fintype.card X)
    (r : X → ℝ) (hr : ∀ x, 0 ≤ r x ∧ r x ≤ 1) :
    ∃ x, x ∉ Y ∧ mean univ r ≤ r x + (Y.card : ℝ) / Fintype.card X := by
  have openSet : (univ \ Y).Nonempty := by
    apply card_pos.mp
    rw [card_sdiff (subset_univ _),card_univ]
    omega
  obtain ⟨x,hx,maximal⟩ := exists_max_image _ r openSet
  refine ⟨x,(mem_sdiff.mp hx).2,?_⟩
  let g (y : X) : ℝ := r x + if y ∈ Y then 1 else 0
  have pointwise (y : X) (_ : y ∈ univ) : r y ≤ g y := by
    unfold g
    by_cases h : y ∈ Y
    · rw [if_pos h]
      linarith only [(hr x).1,(hr y).2]
    · rw [if_neg h,add_zero]
      exact maximal _ (mem_sdiff.mpr ⟨mem_univ _,h⟩)
  apply (mean_le_mean pointwise).trans
  have nn : (univ : Finset X).Nonempty := ⟨x,mem_univ x⟩
  have hY : univ.filter (fun y => y ∈ Y) = Y := by ext; simp
  have h := mean_const nn (r x)
  unfold mean at h ⊢
  unfold g
  rw [sum_add_distrib,add_div,h,sum_boole,hY,card_univ]

variable {F I : Type} [Field F] [Fintype F] {d : ℕ}

theorem sample_mix (G : Finset (Fin d → F)) (P : I → MvPolynomial (Fin d) F)
    (p : Ω → ℝ) (A : Ω → (I → F) → ℝ) :
    sample G P (mix p A) = ∑ o, p o * sample G P (A o) := by
  let inner (v : Fin d → F) (o : Ω) (a : F) := A o (point P v a)
  change mean G (fun v => mean univ (mix p (inner v))) = _
  simp_rw [mean_mix]
  exact mean_mix p (fun o v => mean univ (inner v o)) G

variable [Fintype I]

theorem outside {G : Finset (Fin d → F)} (hg : G.Nonempty)
    {P : I → MvPolynomial (Fin d) F} (Y : Finset (I → F))
    (small : Y.card < Fintype.card (I → F)) {p : Ω → ℝ}
    (pos : ∀ o, 0 ≤ p o) (tot : ∑ o, p o = 1)
    (A : Ω → (I → F) → ℝ) (valid : ∀ o x, 0 ≤ A o x ∧ A o x ≤ 1)
    {δ α : ℝ} (per : ∀ o, sample G P (A o) ≤ mean univ (A o) + δ)
    (complete : ∀ v ∈ G, ∀ a : F, α ≤ mix p A (point P v a)) :
    ∃ x, x ∉ Y ∧ α - δ - (Y.card : ℝ) / Fintype.card (I → F) ≤ mix p A x := by
  have limits (x) : 0 ≤ mix p A x ∧ mix p A x ≤ 1 := by
    constructor
    · exact sum_nonneg (fun o _ => mul_nonneg (pos o) (valid o x).1)
    · exact (sum_le_sum (s := univ) (fun o _ =>
        mul_le_of_le_one_right (pos o) (valid o x).2)).trans tot.le
  have lower : α ≤ sample G P (mix p A) := by
    unfold sample
    apply (mean_const hg α).symm.le.trans
    apply mean_le_mean
    intro v hv
    exact (mean_const univ_nonempty α).symm.le.trans (mean_le_mean fun a _ => complete v hv a)
  have move : sample G P (mix p A) ≤ mean univ (mix p A) + δ := by
    rw [sample_mix,mean_mix]
    exact weighted_le pos tot per
  obtain ⟨x,hx,high⟩ := remove_catalogue Y small _ limits
  exact ⟨x,hx,by linarith⟩

theorem fixedWord (s : Sign F) (two : (2 : F) = 0)
    {U : Finset F} {G : Finset (Fin d → F)}
    (hu : U.Nonempty) (hg : G.Nonempty) (sub : G ⊆ Fintype.piFinset fun _ => U)
    (dense : U.card ^ d ≤ 4 * G.card) {P : I → MvPolynomial (Fin d) F} {e : ℕ}
    (bound : ∀ i, (P i).totalDegree ≤ e) (indep : ∀ w, w ≠ 0 → form P w ≠ 0)
    (Y : Finset (I → F)) (small : Y.card < Fintype.card (I → F)) {p : Ω → ℝ}
    (pos : ∀ o, 0 ≤ p o) (tot : ∑ o, p o = 1)
    (L : Ω → List ((I → F) × Bool)) {α : ℝ}
    (complete : ∀ v ∈ G, ∀ a : F, α ≤ mix p (fun o => cut s (L o)) (point P v a)) :
    ∃ x, x ∉ Y ∧ α - 4 * (e:ℝ) / U.card - (Y.card : ℝ) / Fintype.card (I → F)
      ≤ mix p (fun o => cut s (L o)) x := by
  refine outside hg Y small pos tot _ ?_ ?_ complete
  · intro o x
    rw [cut_indicator s two]
    split <;> norm_num
  · intro o
    have h := flatBound s hu hg sub dense bound indep (L o)
    linarith only [(abs_le.mp h).2]

end SpanSource

#print axioms SpanSource.remove_catalogue
#print axioms SpanSource.outside
#print axioms SpanSource.fixedWord
