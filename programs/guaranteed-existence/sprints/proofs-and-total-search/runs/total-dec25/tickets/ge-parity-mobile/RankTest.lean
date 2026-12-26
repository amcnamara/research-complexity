import Uniform

/-! Interpolate the predicate of avoiding a subspace. The function
tested at level j depends on the projected set alone. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite

def Full (j : ℕ) (Z : Set (Vec j)) : Prop :=
  0 < j ∧ 0 ∉ Z ∧ Submodule.span K Z = ⊤

def test (j : ℕ) (Z : Set (Vec j)) : ℝ :=
  if Full j Z then
    (1 - ∑ i : Fin j, avg (fun p : Maps (Vec j) i => test i (p '' Z))) / rho j
  else 0
termination_by j
decreasing_by exact i.isLt

variable {j m : ℕ}

theorem support {Z : Set (Vec j)} (nz : test j Z ≠ 0) : Full j Z := by
  by_contra e
  rw [test,if_neg e] at nz
  exact nz rfl

theorem avg_bound {X : Type} [Finite X] [Nonempty X] (f : X → ℝ) (b : ℝ)
    (h : ∀ x, |f x| ≤ b) : |avg f| ≤ b := by
  rw [avg,abs_div,abs_of_nonneg (Nat.cast_nonneg (Fintype.card X) : (0:ℝ) ≤ _)]
  apply (div_le_iff₀ (by positivity : 0 < (Fintype.card X : ℝ))).mpr
  refine (abs_sum_le_sum_abs _ _).trans ?_
  have e := sum_le_sum (s := univ) (fun i _ => h i)
  simpa [mul_comm] using e

def cap : ℕ → ℝ
  | 0 => 0
  | j+1 => 4*5^j

theorem cap_sum (j : ℕ) : 1 + ∑ i : Fin (j+1), cap i = 5^j := by
  induction j with
  | zero => simp [cap]
  | succ j ih =>
    rw [Fin.sum_univ_castSucc]
    change 1+((∑ i : Fin (j+1), cap i)+cap (j+1)) = 5^(j+1)
    rw [← add_assoc,ih,cap,pow_succ]
    ring

theorem test_cap (j : ℕ) (Z : Set (Vec j)) : |test j Z| ≤ cap j := by
  induction j using Nat.strong_induction_on with
  | h j ih =>
    cases j with
    | zero => rw [test,if_neg (fun h => (Nat.lt_irrefl 0) h.1)]; simp [cap]
    | succ j =>
      rw [test]
      split
      · have lo := rho_lower (j+1)
        have pos : 0 < rho (j+1) := by linarith
        rw [abs_div,abs_of_pos pos,div_le_iff₀ pos]
        apply (abs_sub _ _).trans
        rw [abs_one]
        refine le_trans (b := 1 + ∑ i : Fin (j+1), cap i) ?_ ?_
        · apply add_le_add_left
          apply (abs_sum_le_sum_abs _ _).trans
          exact sum_le_sum fun i _ => avg_bound _ _ (fun p => ih i i.isLt _)
        rw [cap_sum,cap]
        nlinarith [mul_le_mul_of_nonneg_left lo (show (0:ℝ) ≤ 5^j by positivity)]
      · simp only [abs_zero,cap]; positivity

theorem test_bound (j : ℕ) (Z : Set (Vec j)) : |test j Z| ≤ 5^j := by
  refine (test_cap j Z).trans ?_
  cases j with
  | zero => simp [cap]
  | succ j =>
    rw [cap,pow_succ,mul_comm]
    exact mul_le_mul_of_nonneg_left (by norm_num) (by positivity)

variable {V : Type} [AddCommGroup V] [Module K V] [Finite V]

def level (Y : Set V) (j : ℕ) : ℝ := avg (fun p : Maps V j => test j (p '' Y))

theorem level_image {W : Type} [AddCommGroup W] [Module K W] [Finite W]
    (i : W →ₗ[K] V) (hi : Function.Injective i) (Y : Set W) (j : ℕ) :
    level (i '' Y) j = level Y j := by
  simpa only [level,Set.image_image,LinearMap.comp_apply] using
    restriction i hi (fun p : Maps W j => test j (p '' Y))

theorem invariant (i : Maps (Vec j) j) (hi : Function.Bijective i)
    (Z : Set (Vec j)) (full : Full j Z) : test j (i '' Z) = test j Z := by
  have live : Full j (i '' Z) := by
    refine ⟨full.1,?_,?_⟩
    · rintro ⟨x,hx,e⟩
      exact full.2.1 ((hi.1 (e.trans (map_zero i).symm)) ▸ hx)
    rw [Submodule.span_image,full.2.2,Submodule.map_top,LinearMap.range_eq_top]
    exact hi.2
  rw [test.eq_1 j (i '' Z),if_pos live,test.eq_1 j Z,if_pos full]
  have h (q : Fin j) : level (i '' Z) q = level Z q := level_image i hi.1 Z q
  simp only [level] at h
  simp_rw [h]

theorem full_surjective {p : Maps (Vec m) j} {Z : Set (Vec m)}
    (nz : test j (p '' Z) ≠ 0) : Function.Surjective p := by
  apply LinearMap.range_eq_top.mp
  apply top_unique
  rw [← (support nz).2.2,Submodule.span_le]
  rintro _ ⟨x,_,rfl⟩
  exact ⟨x,rfl⟩

theorem top_level (Z : Set (Vec j)) (full : Full j Z) :
    level Z j = rho j * test j Z := by
  have each (p : Maps (Vec j) j) : test j (p '' Z) =
      (if Function.Bijective p then (1:ℝ) else 0) * test j Z := by
    by_cases e : Function.Bijective p
    · rw [if_pos e,one_mul,invariant p e Z full]
    rw [if_neg e,zero_mul]
    exact Classical.byContradiction fun nz => e
      (Finite.surjective_iff_bijective.mp (full_surjective nz))
  unfold level avg rho
  simp_rw [each]
  rw [← sum_mul,avg,div_mul_eq_mul_div]

theorem above (Z : Set (Vec m)) (lt : m < j) : level Z j = 0 := by
  have each (p : Maps (Vec m) j) : test j (p '' Z) = 0 := by
    by_contra nz
    have h := LinearMap.finrank_range_le p
    rw [LinearMap.range_eq_top.mpr (full_surjective nz),finrank_top] at h
    simp only [Vec,Module.finrank_fintype_fun_eq_card,Fintype.card_fin] at h
    omega
  simp [level,avg,each]

theorem triangle (Z : Set (Vec m)) (full : Full m Z) {k : ℕ} (le : m ≤ k) :
    ∑ j ∈ range (k+1), level Z j = 1 := by
  have tail : ∑ j ∈ range (k+1), level Z j = ∑ j ∈ range (m+1), level Z j := by
    symm
    exact sum_subset (range_mono (by omega)) (fun i _ h => above Z
      (by simp only [mem_range] at h; omega))
  rw [tail, sum_range_succ,top_level Z full, test.eq_1 m Z,if_pos full,Finset.sum_range]
  have pos := rho_lower m
  rw [mul_div_cancel₀ _ (by linarith : rho m ≠ 0)]
  unfold level
  ring

/-- The recursion is coordinate free after uniform averaging. -/
theorem identity (Y : Set V) (ne : Y.Nonempty) {k : ℕ} (size : finrank K V ≤ k) :
    ∑ j ∈ range (k+1), level Y j = if 0 ∈ Y then 0 else 1 := by
  by_cases e : 0 ∈ Y
  · rw [if_pos e]
    apply sum_eq_zero
    intro j _
    have zero (p : Maps V j) : test j (p '' Y) = 0 := by
      by_contra nz
      exact (support nz).2.1 ⟨0,e,map_zero _⟩
    simp [level,avg,zero]
  rw [if_neg e]
  let U := Submodule.span K Y
  let m := finrank K U
  let a := LinearEquiv.ofFinrankEq (R := K) (Vec m) U
    (by simp only [Vec,Module.finrank_fintype_fun_eq_card,Fintype.card_fin]; rfl)
  let i := U.subtype.comp a.toLinearMap
  have inj : Function.Injective i := U.subtype_injective.comp a.injective
  have ran : LinearMap.range i = U := by
    unfold i
    rw [LinearMap.range_comp,LinearMap.range_eq_top.mpr (show Function.Surjective a.toLinearMap from a.surjective),
      Submodule.map_top,Submodule.range_subtype]
  let Z := i ⁻¹' Y
  have image : i '' Z = Y := by
    apply Set.image_preimage_eq_of_subset
    intro y hy
    change y ∈ LinearMap.range i
    rw [ran]
    exact Submodule.subset_span hy
  have pos : 0 < m := by
    apply Nat.pos_of_ne_zero
    intro h
    have hz : U = ⊥ := Submodule.finrank_eq_zero.mp h
    obtain ⟨y,hy⟩ := ne
    have old : y ∈ U := Submodule.subset_span hy
    rw [hz,Submodule.mem_bot] at old
    exact e (old ▸ hy)
  have full : Full m Z := by
    refine ⟨pos,fun h => e (by simpa only [Z,Set.mem_preimage,map_zero] using h),?_⟩
    apply Submodule.map_injective_of_injective (f := i) inj
    rw [Submodule.map_span,image,Submodule.map_top,ran]
  have le : m ≤ k := (Submodule.finrank_le U).trans size
  have same (j : ℕ) : level Y j = level Z j := image ▸ level_image i inj Z j
  simp_rw [same]
  exact triangle Z full le

/-- Every linear map killing C factors uniquely through this quotient.
The projected set can have repetitions, include zero, or span a proper subspace. -/
theorem mask (C : Submodule K V) (Y : Set V) (ne : Y.Nonempty)
    {k : ℕ} (size : finrank K V ≤ k) :
    (∑ j ∈ range (k+1), avg (fun p : Maps (V ⧸ C) j =>
      test j ((p.comp C.mkQ) '' Y))) = if (Y ∩ C).Nonempty then 0 else 1 := by
  have dim : finrank K (V ⧸ C) ≤ k := by
    have h := LinearMap.finrank_range_le C.mkQ
    rw [LinearMap.range_eq_top.mpr C.mkQ_surjective,finrank_top] at h
    exact h.trans size
  have mem : 0 ∈ C.mkQ '' Y ↔ (Y ∩ C).Nonempty := by
    constructor
    · rintro ⟨y,hy,e⟩
      exact ⟨y,hy,Submodule.Quotient.mk_eq_zero C |>.mp e⟩
    rintro ⟨y,hy,he⟩
    exact ⟨y,hy,(Submodule.Quotient.mk_eq_zero C).mpr he⟩
  simpa only [level,Set.image_image,LinearMap.comp_apply,mem] using
    identity (C.mkQ '' Y) (ne.image _) dim

#print axioms Mobile.mask
#print axioms Mobile.test_bound
#print axioms Mobile.triangle
end
end Mobile
