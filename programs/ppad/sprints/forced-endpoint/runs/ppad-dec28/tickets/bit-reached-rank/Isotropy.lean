import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Matrix.Rank
import Mathlib.FieldTheory.Finiteness
import Mathlib.FieldTheory.ChevalleyWarning
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic

/- The mixed coefficient matrix need not be symmetric or invertible.
   Find a large subspace on which its restriction in both slots vanishes. -/
namespace Reached
open Module LinearMap Submodule Finset MvPolynomial
open scoped Classical
noncomputable section
abbrev F := ZMod 3
variable {V : Type} [AddCommGroup V] [Module F V] [FiniteDimensional F V]
abbrev Form (V : Type) [AddCommGroup V] [Module F V] := LinearMap.BilinForm F V

def zeroOn (B : Form V) (S : Submodule F V) :=
  ∀ u ∈ S, ∀ v ∈ S, B u v = 0

set_option maxHeartbeats 800000 in
theorem commonZero {h : ℕ} (forms : Fin h → Form V) (size : 2*h < finrank F V) :
    ∃ x : V, x ≠ 0 ∧ ∀ i, forms i x x = 0 := by
  let b := finBasis F V
  let poly (i : Fin h) : MvPolynomial (Fin (finrank F V)) F :=
    ∑ j, ∑ k, X j * (X k * C (forms i (b j) (b k)))
  have deg (i) : (poly i).totalDegree ≤ 2 := by
    unfold poly
    apply totalDegree_finsetSum_le
    intro j _
    apply totalDegree_finsetSum_le
    intro k _
    refine (totalDegree_mul _ _).trans (add_le_add (totalDegree_X j).le (show _ ≤ 1 from ?_))
    exact (totalDegree_mul _ _).trans (add_le_add (totalDegree_X k).le (show _ ≤ 0 by simp))
  have sumdeg : ∑ i, (poly i).totalDegree < Fintype.card (Fin (finrank F V)) := by
    apply lt_of_le_of_lt (sum_le_sum (fun i _ => deg i))
    simpa [mul_comm] using size
  have ev (x) (i) : eval x (poly i) = forms i (b.equivFun.symm x) (b.equivFun.symm x) := by
    simp [poly, Basis.equivFun_symm_apply, map_sum, LinearMap.sum_apply, mul_sum, mul_assoc]
    rw [Finset.sum_comm]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => mul_left_comm _ _ _
  have dv := char_dvd_card_solutions_of_fintype_sum_lt 3 sumdeg
  refine Classical.byContradiction fun hbad => ?_
  let S := {x // ∀ i, eval x (poly i) = 0}
  let z : S := ⟨0, fun i => by rw [ev]; simp⟩
  have every : ∀ x : S, x = z := by
    intro x
    apply Subtype.ext
    change x.val = 0
    refine Classical.byContradiction fun ne => ?_
    apply hbad
    refine ⟨b.equivFun.symm x.val, by exact fun e => ne (b.equivFun.symm.injective (e.trans (map_zero _).symm)), fun i => ?_⟩
    rw [← ev]
    exact x.property i
  have one : Fintype.card S = 1 := Fintype.card_eq_one_iff.mpr ⟨z,every⟩
  have aux : 3 ∣ Fintype.card S := by
    convert dv using 2
  rw [one] at aux
  norm_num at aux

#print axioms commonZero

def orbit (T : V →ₗ[F] V) (x : V) (h : ℕ) : Submodule F V :=
  span F {u | ∃ i : ℕ, i < h ∧ u = T^[i] x}

theorem orbit_step (T : V →ₗ[F] V) (x : V) (h : ℕ) :
    h ≤ finrank F (orbit T x h) ∨ ∀ u ∈ orbit T x h, T u ∈ orbit T x h := by
  induction h with
  | zero => exact Or.inl (Nat.zero_le _)
  | succ h ih =>
    have mono : orbit T x h ≤ orbit T x (h+1) := by
      apply span_mono
      rintro _ ⟨i,hi,rfl⟩
      exact ⟨i,by omega,rfl⟩
    have step : ∀ u ∈ orbit T x h, T u ∈ orbit T x (h+1) := by
      intro u hu
      induction hu using Submodule.span_induction with
      | mem v hv =>
        obtain ⟨i,hi,rfl⟩ := hv
        exact subset_span ⟨i+1,by omega, by rw [Function.iterate_succ_apply']⟩
      | zero => simp
      | add a b _ _ ha hb => rw [map_add]; exact add_mem ha hb
      | smul a v _ hv => rw [map_smul]; exact Submodule.smul_mem _ _ hv
    by_cases eq : orbit T x h = orbit T x (h+1)
    · right
      rw [← eq] at step ⊢
      exact step
    left
    have lt := Submodule.finrank_lt_finrank_of_lt (lt_of_le_of_ne mono eq)
    rcases ih with bd|closed
    · omega
    by_cases z : h = 0
    · omega
    exfalso
    apply eq
    refine le_antisymm mono (span_le.mpr ?_)
    rintro _ ⟨i,hi,rfl⟩
    induction i with
    | zero => exact subset_span ⟨0,by omega,rfl⟩
    | succ i ih =>
      rw [Function.iterate_succ_apply']
      exact closed _ (ih (by omega))

omit [FiniteDimensional F V] in
theorem orbit_zero (B : Form V) (T : V →ₗ[F] V)
    (asym : ∀ u v, B u v = B v (T u)) (x : V) {h : ℕ}
    (q : ∀ i, i < h → B x (T^[i+1] x) = 0) :
    zeroOn B (orbit T x h) := by
  have gens (i j : ℕ) (hi : i < h) (hj : j < h) : B (T^[i] x) (T^[j] x) = 0 := by
    induction i generalizing j with
    | zero =>
      cases j with
      | zero =>
        change B x x = 0
        rw [asym]
        exact q 0 hi
      | succ j => exact q j (by omega)
    | succ i ih =>
      cases j with
      | zero =>
        change B (T^[i+1] x) x = 0
        rw [asym]
        rw [← Function.iterate_succ_apply' T (i+1)]
        exact q (i+1) hi
      | succ j =>
        rw [Function.iterate_succ_apply', Function.iterate_succ_apply' T j,
          ← asym, ← asym]
        exact ih j (by omega) (by omega)
  have right (i) (hi : i < h) : orbit T x h ≤ ker (B (T^[i] x)) := by
    apply span_le.mpr
    rintro _ ⟨j,hj,rfl⟩
    exact gens i j hi hj
  intro u hu v hv
  have left : orbit T x h ≤ ker (B.flip v) := by
    apply span_le.mpr
    rintro _ ⟨i,hi,rfl⟩
    exact right i hi hv
  exact left hu

theorem perpendicular (B : Form V) (W : Submodule F V) (hw : zeroOn B W) :
    ∃ K : Submodule F V, W ≤ K ∧ finrank F V ≤ finrank F W + finrank F K ∧
      ∀ v ∈ K, ∀ u ∈ W, B v u = 0 := by
  let L : V →ₗ[F] Dual F W := W.dualRestrict.comp B
  have eq := L.finrank_range_add_finrank_ker
  have bd := (LinearMap.range L).finrank_le
  rw [Subspace.dual_finrank_eq] at bd
  refine ⟨ker L, ?_, by omega, ?_⟩
  · intro x hx
    apply LinearMap.mem_ker.mpr
    ext y
    exact hw _ hx _ y.property
  · intro v hv u hu
    exact DFunLike.congr_fun (LinearMap.mem_ker.mp hv) (⟨u,hu⟩ : W)

theorem step (B : Form V) (h : ℕ) (hp : 0 < h) (size : 2*h < finrank F V) :
    (∃ S : Submodule F V, h ≤ finrank F S ∧ zeroOn B S) ∨
      ∃ W K : Submodule F V, 0 < finrank F W ∧ W ≤ K ∧ finrank F V ≤ finrank F W + finrank F K ∧
        ∀ u ∈ W, ∀ v ∈ K, B u v = 0 ∧ B v u = 0 := by
  by_cases inj : Function.Injective B.flip
  · let e : V ≃ₗ[F] Dual F V := B.flip.linearEquivOfInjective inj Subspace.dual_finrank_eq.symm
    let T : V →ₗ[F] V := e.symm.toLinearMap.comp B
    have asym (u v : V) : B u v = B v (T u) :=
      DFunLike.congr_fun (e.apply_symm_apply (B u)).symm v
    let forms (i : Fin h) : Form V :=
      (T^((i:ℕ)+1) : Module.End F V).dualMap.comp B
    obtain ⟨x,hx,q⟩ := commonZero forms size
    let W := orbit T x h
    have iso : zeroOn B W := orbit_zero B T asym x (by
      intro i hi
      have eq := q ⟨i,hi⟩
      change B x ((T^(i+1) : Module.End F V) x) = 0 at eq
      rwa [Module.End.pow_apply] at eq)
    rcases orbit_step T x h with big|stable
    · exact Or.inl ⟨W,big,iso⟩
    right
    have pos : W ≠ ⊥ := W.ne_bot_iff.mpr ⟨x, subset_span ⟨0,hp,rfl⟩, hx⟩
    obtain ⟨K,le,bd,perp⟩ := perpendicular B W iso
    refine ⟨W,K, Nat.pos_of_ne_zero (mt Submodule.finrank_eq_zero.mp pos), le,bd, ?_⟩
    intro u hu v hv
    exact ⟨(asym _ _).trans (perp _ hv _ (stable u hu)), perp _ hv _ hu⟩
  · right
    let W := ker B.flip
    have pos : W ≠ ⊥ := mt LinearMap.ker_eq_bot.mp inj
    have rad (u) (hu : u ∈ W) (v) : B v u = 0 :=
      DFunLike.congr_fun (LinearMap.mem_ker.mp hu) v
    obtain ⟨K,le,bd,perp⟩ := perpendicular B.flip W (fun u hu v _ => rad u hu v)
    exact ⟨W,K,Nat.pos_of_ne_zero (mt Submodule.finrank_eq_zero.mp pos),le,bd,
      fun u hu v hv => ⟨perp _ hv _ hu, rad _ hu _⟩⟩

/-- The singular and nonsingular cases both leave a complement losing at most
    two dimensions per totally isotropic dimension already gained. -/
theorem gain (h : ℕ) :
    ∀ {V : Type} [AddCommGroup V] [Module F V] [FiniteDimensional F V] (B : Form V),
    2*h < finrank F V → ∃ S : Submodule F V, h ≤ finrank F S ∧ zeroOn B S := by
  induction h using Nat.strong_induction_on with
  | h h ih =>
    intro V _ _ _ B size
    by_cases hz : h = 0
    · exact ⟨⊥, by omega, fun u hu v _ => by change u = 0 at hu; simp [hu]⟩
    rcases step B h (by omega) size with done | ⟨W,K,hw,le,bd,perp⟩
    · exact done
    by_cases sufficient : h ≤ finrank F W
    · exact ⟨W,sufficient, fun u hu v hv => (perp u hu v (le hv)).1⟩
    obtain ⟨C,co⟩ := W.exists_isCompl
    let M := C ⊓ K
    have dis : Disjoint W M := co.disjoint.mono_right inf_le_left
    have sum : W ⊔ M = K := by
      change W ⊔ (C ⊓ K) = K
      rw [← sup_inf_assoc_of_le C le, co.sup_eq_top, top_inf_eq]
    have rank := Submodule.finrank_sup_add_finrank_inf_eq W M
    rw [sum,dis.eq_bot,finrank_bot] at rank
    obtain ⟨J, hj, iso⟩ := ih (h-finrank F W) (by omega) (LinearMap.BilinForm.restrict B M)
      (by omega)
    let P := J.map M.subtype
    have pm : P ≤ M := Submodule.map_subtype_le _ _
    have pk : P ≤ K := pm.trans inf_le_right
    have dim := Submodule.finrank_sup_add_finrank_inf_eq W P
    rw [(dis.mono_right pm).eq_bot,finrank_bot] at dim
    have eq : finrank F P = finrank F J := Submodule.finrank_map_subtype_eq _ _
    refine ⟨W ⊔ P, by omega, ?_⟩
    have iso' : zeroOn B P := by
      intro a ha b hb
      obtain ⟨p,hp,rfl⟩ := Submodule.mem_map.mp ha
      obtain ⟨q,hq,rfl⟩ := Submodule.mem_map.mp hb
      exact iso _ hp _ hq
    intro x hx y hy
    obtain ⟨u,hu,v,hv,rfl⟩ := Submodule.mem_sup.mp hx
    obtain ⟨u',hu',v',hv',rfl⟩ := Submodule.mem_sup.mp hy
    simp only [map_add, LinearMap.add_apply, (perp u hu u' (le hu')).1,
      (perp u hu v' (pk hv')).1, (perp u' hu' v (pk hv)).2, iso' v hv v' hv', add_zero]

#print axioms gain

variable {X A : Type} [Fintype X] [Fintype A]
abbrev Binary := ZMod 2

theorem labelRank (R : Matrix X X Binary) (lab : X → A)
    (correct : ∀ x y, lab x = lab y → R x y = if x = y then 1 else 0) :
    Fintype.card X ≤ Fintype.card A * R.rank := by
  let S := span Binary (Set.range R.col)
  let b := finBasis Binary S
  let col (y : X) : S := ⟨R.col y, subset_span (Set.mem_range_self y)⟩
  let D := finrank Binary S
  have row (x y) : ∑ i, (b i).val x * b.equivFun (col y) i = R x y := by
    have eq := congrArg (fun z : S => z.val x) (b.equivFun.symm_apply_apply (col y))
    rw [Basis.equivFun_symm_apply] at eq
    simpa [Submodule.coe_sum, Finset.sum_apply, mul_comm, col, Matrix.col] using eq
  let L : Matrix X (A × Fin D) Binary :=
    Matrix.of (fun x i => if lab x = i.1 then (b i.2).val x else 0)
  let H : Matrix (A × Fin D) X Binary :=
    Matrix.of (fun i y => if lab y = i.1 then b.equivFun (col y) i.2 else 0)
  have eye : L * H = 1 := by
    ext x y
    rw [Matrix.mul_apply, Fintype.sum_prod_type, Matrix.one_apply, sum_eq_single (lab x)]
    · by_cases e : lab x = lab y
      · simpa [L,H,← e,D] using (row x y).trans (correct x y e)
      · have ne : x ≠ y := fun h => e (congrArg lab h)
        simp [L,H,Ne.symm e,ne]
    · intro a _ ne
      simp [L,Ne.symm ne]
    · simp
  have rank := (Matrix.rank_mul_le_left L H).trans L.rank_le_card_width
  rw [eye, Matrix.rank_one] at rank
  rw [Matrix.rank_eq_finrank_span_cols]
  simpa [D,S] using rank

variable {t : ℕ}

/-- Only the mixed differences have to be bilinear. No constraints are imposed
    on entries off the zero transcript. The index X lists reached diagonals. -/
theorem cosetRank (U : Submodule F V) (q : V → V → Fin t → F)
    (B : Fin t → Form V)
    (mixed : ∀ x y v w j, q x v j - q y v j =
      q x w j - q y w j + B j (x-y) (v-w))
    (iso : ∀ j, zeroOn (B j) U)
    (word : X → V) (diag : ∀ x, q (word x) (word x) = 0)
    (R : Matrix X X Binary)
    (valid : ∀ x y, q (word x) (word y) = 0 → R x y = if x = y then 1 else 0) :
    Fintype.card X ≤ 3^(finrank F (V ⧸ U) + t) * R.rank := by
  let tag : V → V ⧸ U := Submodule.Quotient.mk
  have surj : Function.Surjective tag := Submodule.Quotient.mk_surjective U
  let a := Function.surjInv surj
  have right : ∀ i, tag (a i) = i := Function.rightInverse_surjInv surj
  let lab (x : X) := (tag (word x), q (word x) (a (tag (word x))))
  have h (x y) (e : lab x = lab y) : q (word x) (word y) = 0 := by
    obtain ⟨s,f⟩ := Prod.mk.inj e
    rw [s] at f
    have u : word x - word y ∈ U := (Submodule.Quotient.eq U).mp s
    have v : word y - a (tag (word y)) ∈ U :=
      (Submodule.Quotient.eq U).mp (right _).symm
    funext j
    have m := mixed (word x) (word y) (word y) (a (tag (word y))) j
    rw [diag y, f, iso j _ u _ v] at m
    simpa using m
  letI : Fintype (V ⧸ U) := Fintype.ofEquiv (Fin (finrank F (V ⧸ U)) → F) (finBasis F (V ⧸ U)).equivFun.symm
  have bd := labelRank R lab (fun x y e => valid x y (h x y e))
  rw [Fintype.card_prod, Module.card_eq_pow_finrank (K := F) (V := V ⧸ U),
      Fintype.card_fun, Fintype.card_fin, ZMod.card, ← pow_add] at bd
  exact bd

#print axioms cosetRank

/-- The probes may have arbitrary pure row and column terms. On E their
    mixed forms need only be scalar multiples of one arbitrary form. -/
theorem sharedRank (E : Submodule F V) (q : V → V → Fin t → F)
    (B : Fin t → Form V)
    (mixed : ∀ x y v w j, q x v j - q y v j =
      q x w j - q y w j + B j (x-y) (v-w))
    (C : Form E) (c : Fin t → F)
    (shared : ∀ j (x y : E), B j x y = c j * C x y)
    (word : X → V) (diag : ∀ x, q (word x) (word x) = 0)
    (R : Matrix X X Binary)
    (valid : ∀ x y, q (word x) (word y) = 0 → R x y = if x = y then 1 else 0) :
    ∃ a : ℕ, 2*a ≤ finrank F V + finrank F (V ⧸ E) + 2 ∧
      Fintype.card X ≤ 3^(a+t) * R.rank := by
  have part : ∃ S : Submodule F E, finrank F E ≤ 2 * finrank F S + 2 ∧ zeroOn C S := by
    by_cases e : finrank F E = 0
    · exact ⟨⊥, by omega, fun u hu v _ => by change u = 0 at hu; simp [hu]⟩
    obtain ⟨S,hs,iso⟩ := gain ((finrank F E - 1)/2) C (by omega)
    exact ⟨S,by omega,iso⟩
  obtain ⟨S,dim,iso⟩ := part
  let U := S.map E.subtype
  have vanish (j) : zeroOn (B j) U := by
    intro x hx y hy
    obtain ⟨u,hu,rfl⟩ := Submodule.mem_map.mp hx
    obtain ⟨v,hv,rfl⟩ := Submodule.mem_map.mp hy
    exact (shared j u v).trans (by rw [iso u hu v hv, mul_zero])
  refine ⟨_,?_, cosetRank U q B mixed vanish word diag R valid⟩
  have h1 := E.finrank_quotient_add_finrank
  have h2 := U.finrank_quotient_add_finrank
  have eq : finrank F U = finrank F S := Submodule.finrank_map_subtype_eq _ _
  omega

#print axioms sharedRank

end
end Reached
