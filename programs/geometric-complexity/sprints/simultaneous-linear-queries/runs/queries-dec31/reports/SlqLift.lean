import SlqExposure
import SlqPrices

/- Only the inequalities in the positive lift are needed. The domain
   already parametrizes the affine equations, and may have lineality. -/
namespace SlqLift
open SlqQuery SlqCheck SlqExposure SlqStep Finset
open scoped Pointwise
noncomputable section

structure Lift (A I E : Type) [AddCommGroup E] [Module ℝ E] where
  row : I → E →ₗ[ℝ] ℝ
  limit : I → ℝ
  proj : E →ₗ[ℝ] Point A
  bias : Point A

variable {A B I E : Type} [AddCommGroup E] [Module ℝ E] {u r : ℕ}

def Lift.feas (L : Lift A I E) : Set E := {x | ∀ i, L.row i x ≤ L.limit i}
def Lift.out (L : Lift A I E) (x : E) : Point A := L.proj x + L.bias
def Lift.image (L : Lift A I E) := L.out '' L.feas

/-- Any nonempty finite generator set for the unknown summand is allowed.
    No inequalities on its own lift are included here. -/
inductive Cost (A : Type) : ℕ → Prop where
  | mk {I E : Type} [Fintype I] [AddCommGroup E] [Module ℝ E]
      (L : Lift A I E) (Q : Set (Point A)) (fin : Q.Finite)
      (ne : Q.Nonempty) (exactImage : L.image = hull Q) : Cost A (Fintype.card I)

theorem relabel {N : ℕ} (e : B ≃ A) (h : Cost A N) : Cost B N := by
  cases h with
  | @mk I E _ _ _ L Q fin ne exactImage =>
    let P := pull e
    let M : Lift B I E := ⟨L.row, L.limit, P.comp L.proj, P L.bias⟩
    have eq : M.out = fun x => P (L.out x) := by
      funext x
      simp [M, Lift.out]
    have hv : P '' Set.range ver = Set.range ver := by
      apply Set.Subset.antisymm
      · rintro _ ⟨_, ⟨w,rfl⟩, rfl⟩
        exact ⟨w ∘ e, rfl⟩
      · rintro _ ⟨w,rfl⟩
        refine ⟨_, ⟨w ∘ e.symm,rfl⟩, ?_⟩
        funext i j
        simp [P, pull, ver]
    refine Cost.mk M (P '' Q) (fin.image P) (ne.image P) ?_
    change M.out '' L.feas = _
    rw [eq, ← Set.image_image, show L.out '' L.feas = hull Q from exactImage]
    unfold hull
    rw [LinearMap.image_convexHull, Set.image_add, hv]

/-- Pick four-point differences upstairs once and keep them fixed through
    the query and perturbation choices. No global linear section is needed. -/
theorem directions (L : Lift (Parent u r A) I E)
    {Q : Set (Point (Parent u r A))} (ne : Q.Nonempty) (cover : L.image = hull Q) :
    ∃ d : Fin u → Fin u → E, ∀ i j, L.proj (d i j) = rectangle r A i j := by
  obtain ⟨q,hq⟩ := ne
  have h (w : Word (Parent u r A)) : ∃ x, L.out x = ver w + q := by
    have mem : ver w + q ∈ L.image := by
      rw [cover]
      exact subset_convexHull ℝ _ (Set.mem_add.mpr ⟨_,⟨w,rfl⟩,_,hq,rfl⟩)
    obtain ⟨x,_,hx⟩ := mem
    exact ⟨x,hx⟩
  choose x hx using h
  have hp w : L.proj (x w) = ver w + q - L.bias := eq_sub_of_add_eq (hx w)
  refine ⟨fun i j => x (probe r A (unit i) (unit j)) - x (probe r A (unit i) blank) -
    x (probe r A blank (unit j)) + x (probe r A (blank (u := u)) blank), fun i j => ?_⟩
  simp only [map_sub, map_add, hp, rectangle]
  abel

def readout (d : Fin u → Fin u → E) : (E →ₗ[ℝ] ℝ) →ₗ[ℝ] Square u where
  toFun g i j := g (d i j)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

def Lift.win (L : Lift A I E) (f : Point A →ₗ[ℝ] ℝ) (c : ℝ) : Set E :=
  {x | x ∈ L.feas ∧ f (L.out x) = c}
def Lift.slack (L : Lift A I E) (x : E) (i : I) := L.limit i - L.row i x

/-- Every row tight at the returned point is tight on the whole preimage. -/
theorem simultaneous [Fintype I] (L : Lift A I E) (f : Point A →ₗ[ℝ] ℝ)
    (c : ℝ) (ne : (L.win f c).Nonempty) :
    ∃ x ∈ L.win f c, ∀ i, L.slack x i = 0 → ∀ y ∈ L.win f c,
      L.row i y = L.limit i := by
  classical
  suffices aux : ∀ S : Finset I, ∃ x ∈ L.win f c, ∀ i ∈ S, L.slack x i = 0 →
      ∀ y ∈ L.win f c, L.row i y = L.limit i by
    obtain ⟨x,hx,h⟩ := aux univ
    exact ⟨x,hx,fun i => h i (mem_univ i)⟩
  intro S
  induction S using Finset.induction_on with
  | empty =>
    obtain ⟨x,hx⟩ := ne
    exact ⟨x,hx,by simp⟩
  | @insert i S _ ih =>
    obtain ⟨x,hx,old⟩ := ih
    by_cases all : ∀ y ∈ L.win f c, L.row i y = L.limit i
    · refine ⟨x,hx,fun j hj ht => ?_⟩
      rcases mem_insert.mp hj with rfl | h
      · exact all
      · exact old j h ht
    push_neg at all
    obtain ⟨y,hy,hne⟩ := all
    let m := (2:ℝ)⁻¹ • (x + y)
    have mid (j : I) : L.row j m = (2:ℝ)⁻¹ * (L.row j x + L.row j y) := by
      simp [m, mul_add]
    have hm : m ∈ L.win f c := by
      constructor
      · intro j
        rw [mid]
        linarith [hx.1 j, hy.1 j]
      · have e₁ := hx.2
        have e₂ := hy.2
        simp only [Lift.out, m, map_add, map_smul, smul_eq_mul] at e₁ e₂ ⊢
        linarith
    refine ⟨m,hm,fun j hj ht => ?_⟩
    unfold Lift.slack at ht
    rw [mid] at ht
    rcases mem_insert.mp hj with rfl | h
    · exact (hne (by linarith [hx.1 j, hy.1 j])).elim
    · apply old j h
      unfold Lift.slack
      linarith [hx.1 j, hy.1 j]

/-- Work in the linear subspace left by the new equations. Only
    inequalities outside the whole-face tight set are charged. -/
theorem cut [Fintype I] (L : Lift A I E) (f : Point A →ₗ[ℝ] ℝ) (c : ℝ)
    (x : E) (hx : x ∈ L.win f c)
    (all : ∀ i, L.slack x i = 0 → ∀ y ∈ L.win f c, L.row i y = L.limit i)
    (P : Point A →ₗ[ℝ] Point B)
    (Q' : Set (Point B)) (fin : Q'.Finite) (ne : Q'.Nonempty)
    (proj : P '' face L.image f c = hull Q') :
    Cost B (Fintype.card I - Fintype.card {i // L.slack x i = 0}) := by
  classical
  let K := LinearMap.ker (f.comp L.proj) ⊓
    ⨅ i : {i // L.slack x i = 0}, LinearMap.ker (L.row i.val)
  let J := {i // ¬ L.slack x i = 0}
  let M : Lift B J K :=
    ⟨fun j => (L.row j.val).domRestrict K, fun j => L.slack x j.val,
      (P.comp L.proj).domRestrict K, P (L.out x)⟩
  have out (v : K) : M.out v = P (L.out (v.val + x)) := by
    change P (L.proj v.val) + P (L.out x) = _
    simp only [Lift.out, map_add, add_assoc]
  have size : Fintype.card J = Fintype.card I - Fintype.card {i // L.slack x i = 0} :=
    Fintype.card_subtype_compl _
  rw [← size]
  refine Cost.mk M Q' fin ne ?_
  rw [← proj]
  apply Set.Subset.antisymm
  · rintro _ ⟨v,hv,rfl⟩
    have h : v.val + x ∈ L.feas := by
      intro i
      rw [map_add]
      by_cases h : L.slack x i = 0
      · have hz : L.row i v.val = 0 :=
          (Submodule.mem_iInf _).mp v.property.2 ⟨i,h⟩
        rw [hz, zero_add]
        exact hx.1 i
      · exact le_sub_iff_add_le.mp (show L.row i v.val ≤ L.limit i - L.row i x
          from hv ⟨i,h⟩)
    refine ⟨_, ⟨⟨_, h, rfl⟩, ?_⟩, (out v).symm⟩
    have hz : f (L.proj v.val) = 0 := v.property.1
    rw [Lift.out, map_add L.proj, add_assoc, map_add, hz, zero_add]
    exact hx.2
  · rintro _ ⟨_, ⟨⟨y,hy,rfl⟩,fy⟩, rfl⟩
    have hw : y ∈ L.win f c := ⟨hy,fy⟩
    have hk : y - x ∈ K := by
      constructor
      · change f (L.proj (y - x)) = 0
        have fx := hx.2
        simp only [Lift.out, map_add, map_sub] at fx fy ⊢
        linarith
      · apply (Submodule.mem_iInf _).mpr
        intro i
        change L.row i.val (y - x) = 0
        rw [map_sub, all _ i.property _ hw, all _ i.property _ hx, sub_self]
    let v : K := ⟨y-x,hk⟩
    refine ⟨v, fun i => ?_, ?_⟩
    · change L.row i.val (y - x) ≤ L.limit i.val - L.row i.val x
      rw [map_sub]
      linarith [hy i.val]
    · rw [out, show v.val + x = y by exact sub_add_cancel y x]

/-- Pay the forcing price directly on the tight rows, with the full
    comparison against feasible directions in the lift. -/
theorem paid [Fintype I] (L : Lift (Parent u r A) I E)
    (d : Fin u → Fin u → E) (hd : ∀ i j, L.proj (d i j) = rectangle r A i j)
    (a : Request u) (z : Vec u)
    (price : ∀ S : Finset I, outer a z ∈ Submodule.span ℝ
      ((fun i => readout d (L.row i)) '' (S : Set I)) → T u ≤ S.card)
    (c : ℝ) (x : E) (hx : x ∈ L.win (score a z) c)
    (bound : ∀ y ∈ L.image, score a z y ≤ c) :
    T u ≤ Fintype.card {i // L.slack x i = 0} := by
  classical
  let f := score (r := r) (A := A) a z
  have opt (v : E) (hv : ∀ i, L.row i v ≤ L.slack x i) : (f.comp L.proj) v ≤ 0 := by
    have hm : v + x ∈ L.feas := by
      intro i
      rw [map_add]
      exact le_sub_iff_add_le.mp (hv i)
    have le : f (L.out (v+x)) ≤ c := bound _ ⟨_,hm,rfl⟩
    have he : f (L.out x) = c := hx.2
    rw [Lift.out, map_add L.proj, add_assoc, map_add, show f (L.proj x + L.bias) = c from he] at le
    exact le_of_add_le_add_right (le.trans_eq (zero_add c).symm)
  have h := PriceColumns.tightSpan L.row (L.slack x) (f.comp L.proj)
    (fun i => sub_nonneg.mpr (hx.1 i)) opt
  have hm := Submodule.mem_map_of_mem (f := readout d) h
  have he : readout d (f.comp L.proj) = outer a z := by
    funext i j
    change f (L.proj (d i j)) = _
    rw [hd]
    exact mixed a z i j
  rw [Submodule.map_span, he] at hm
  rw [Fintype.card_subtype]
  apply price
  apply Submodule.span_mono _ hm
  rintro _ ⟨_,⟨i,rfl⟩,rfl⟩
  exact ⟨i.val, mem_filter.mpr ⟨mem_univ _,i.property⟩,rfl⟩

/-- One actual reduction, with no condition on the next summand and no
    restriction on how the next lift will be chosen. -/
theorem drop {N : ℕ} (hu : 0 < u) (h : Cost (Parent u (reg u) A) N) (cap : N ≤ u^3) :
    ∃ M, Cost (Bank u A) M ∧ M + T u ≤ N := by
  classical
  cases h with
  | @mk I E _ _ _ L Q fin ne cover =>
    obtain ⟨d,hd⟩ := directions L ne cover
    obtain ⟨a,z,hz,hprice⟩ := force hu (fun i => readout d (L.row i)) cap
    obtain ⟨c,Q',fin',ne',bound,proj⟩ := SlqExposure.restrict hu a hz Q fin ne
    rw [← cover] at proj bound
    have winner : (L.win (score a z) c).Nonempty := by
      obtain ⟨w,hw⟩ := hull_nonempty ne'
      rw [← proj] at hw
      obtain ⟨_,⟨⟨y,hy,rfl⟩,ey⟩,_⟩ := hw
      exact ⟨y,hy,ey⟩
    obtain ⟨x,hx,all⟩ := simultaneous L (score a z) c winner
    have price := paid L d hd a z hprice c x hx bound
    have rows : Fintype.card {i // L.slack x i = 0} ≤ Fintype.card I :=
      Fintype.card_subtype_le _
    exact ⟨_,cut L (score a z) c x hx all (pull keep) Q' fin' ne' proj,by omega⟩

theorem iterate [Fintype A] {N : ℕ} (hu : 0 < u) (k : ℕ)
    (fit : 2*u + k*reg u ≤ Fintype.card A) (h : Cost A N) (cap : N ≤ u^3) :
    k * T u ≤ N := by
  induction k generalizing A N with
  | zero => simp
  | succ k ih =>
    let t := Fintype.card A - (2*u + reg u)
    let X := Parent u (reg u) (Fin t)
    have hx : Fintype.card X = Fintype.card A := by
      simp only [X, Parent, Bank, Fintype.card_sum, Fintype.card_fin, t]
      rw [Nat.succ_mul k] at fit
      omega
    obtain ⟨M,child,dec⟩ := drop hu (relabel (Fintype.equivOfCardEq hx) h) cap
    have hf : 2*u + k*reg u ≤ Fintype.card (Bank u (Fin t)) := by
      simp only [Bank, Fintype.card_sum, Fintype.card_fin, t]
      rw [Nat.succ_mul k] at fit
      omega
    have lower := ih hf child (by omega)
    rw [Nat.succ_mul]
    omega

/-- The row count of the positive lift alone. The right side of (A)
    follows even if no presentation of the other summand is given. -/
theorem positive [Fintype A] {N : ℕ} (h : Cost A N)
    (size : u = Fintype.card A / 5) (hu : 128 ≤ u) :
    steps (Fintype.card A) u * T u ≤ N := by
  obtain ⟨hs,hf⟩ := SlqStep.fit size hu
  by_cases cap : N ≤ u^3
  · exact iterate (by omega) _ hf h cap
  · have ht : T u ≤ u^2 := (attained u).2 (fallback u)
    have le := Nat.mul_le_mul (show steps (Fintype.card A) u ≤ u by omega) ht
    rw [show u*u^2 = u^3 by ring] at le
    omega

theorem pair [Fintype A] {N : ℕ} (h : Cost A N)
    (size : u = Fintype.card A / 5) (hu : 128 ≤ u) (negativeRows : ℕ) :
    steps (Fintype.card A) u * T u ≤ N + negativeRows :=
  (positive h size hu).trans (Nat.le_add_right _ _)

#print axioms directions
#print axioms simultaneous
#print axioms cut
#print axioms paid
#print axioms drop
#print axioms iterate
#print axioms positive
#print axioms pair
end
end SlqLift
