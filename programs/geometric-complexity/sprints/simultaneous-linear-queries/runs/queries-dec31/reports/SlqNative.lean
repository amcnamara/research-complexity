import SlqLift

/- Use singles and unordered pairs, with the equations of the input
   descriptions explicit. Index sets for the two lifts are independent. -/
namespace SlqNative
open SlqExposure SlqLift SlqQuery SlqStep
open scoped Pointwise
noncomputable section

abbrev Pairs (n : ℕ) := {p : Fin n × Fin n // p.1 < p.2}
abbrev Coord (n : ℕ) := Fin n ⊕ Pairs n
abbrev Display (n : ℕ) := Coord n → ℝ
variable {n u : ℕ}

def word (x : Word (Fin n)) : Display n :=
  Sum.elim (fun i => bit (x i)) (fun p => bit (x p.val.1) * bit (x p.val.2))

def whereAt (i j : Fin n) : Coord n :=
  if h : i < j then .inr ⟨(i,j),h⟩
  else if k : j < i then .inr ⟨(j,i),k⟩ else .inl i

def expand (n : ℕ) : Display n →ₗ[ℝ] Point (Fin n) where
  toFun p i j := p (whereAt i j)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem vertex (x : Word (Fin n)) : expand n (word x) = ver x := by
  funext i j
  change word x (whereAt i j) = _
  rcases lt_trichotomy i j with h | rfl | h
  · simp [whereAt, h, word, ver]
  · cases hx : x i <;> simp [whereAt, word, ver, bit, hx]
  · simp [whereAt, h, not_lt.mpr h.le, word, ver, mul_comm]

def corr (n : ℕ) := convexHull ℝ (Set.range (word (n := n)))

theorem embedded (Q : Set (Display n)) :
    expand n '' (corr n + convexHull ℝ Q) = hull (expand n '' Q) := by
  have hw : expand n '' Set.range word = Set.range ver := by
    rw [← Set.range_comp]
    exact congrArg Set.range (funext (fun x => vertex x))
  unfold corr hull
  rw [Set.image_add, LinearMap.image_convexHull, LinearMap.image_convexHull,
      hw, convexHull_add]

/-- Count the printed inequality indices. Arbitrary real affine equations
    are free, as are the affine output maps. -/
inductive Presents (s : Set (Display n)) : ℕ → Prop where
  | mk {I J E : Type} [Fintype I] [AddCommGroup E] [Module ℝ E]
      (row : I → E →ₗ[ℝ] ℝ) (limit : I → ℝ)
      (eqn : J → E →ₗ[ℝ] ℝ) (rhs : J → ℝ)
      (π : E →ₗ[ℝ] Display n) (bias : Display n)
      (image : (fun v => π v + bias) ''
        {v | (∀ i, row i v ≤ limit i) ∧ (∀ j, eqn j v = rhs j)} = s) :
      Presents s (Fintype.card I)

theorem eliminate {N : ℕ} (Q : Set (Display n)) (fin : Q.Finite) (ne : Q.Nonempty)
    (h : Presents (corr n + convexHull ℝ Q) N) : Cost (Fin n) N := by
  cases h with
  | @mk I J E _ _ _ row limit eqn rhs π bias image =>
    let S := {v | (∀ i, row i v ≤ limit i) ∧ (∀ j, eqn j v = rhs j)}
    let F := fun v => π v + bias
    have hS : (expand n) '' (F '' S) = hull (expand n '' Q) :=
      (congrArg (fun t => expand n '' t) image).trans (embedded Q)
    obtain ⟨w,hw⟩ := hull_nonempty (ne.image (expand n))
    rw [← hS] at hw
    obtain ⟨_,⟨x,hx,rfl⟩,_⟩ := hw
    let K := ⨅ j, LinearMap.ker (eqn j)
    let L : Lift (Fin n) I K :=
      ⟨fun i => (row i).domRestrict K, fun i => limit i - row i x,
        ((expand n).comp π).domRestrict K, expand n (F x)⟩
    have out (v : K) : L.out v = expand n (F (v.val + x)) := by
      change expand n (π v.val) + expand n (F x) = _
      simp only [F, map_add, add_assoc]
    refine Cost.mk L _ (fin.image (expand n)) (ne.image (expand n)) ?_
    rw [← hS]
    apply Set.Subset.antisymm
    · rintro _ ⟨v,hv,rfl⟩
      refine ⟨_,⟨v.val + x, ⟨fun i => ?_, fun j => ?_⟩, rfl⟩, (out v).symm⟩
      · rw [map_add]
        exact le_sub_iff_add_le.mp (hv i)
      · have hz : eqn j v.val = 0 := (Submodule.mem_iInf _).mp v.property j
        rw [map_add, hz, zero_add, hx.2 j]
    · rintro _ ⟨_,⟨y,hy,rfl⟩,rfl⟩
      have hk : y - x ∈ K := by
        apply (Submodule.mem_iInf _).mpr
        intro j
        change eqn j (y - x) = 0
        rw [map_sub, hx.2 j, hy.2 j, sub_self]
      let v : K := ⟨y-x,hk⟩
      refine ⟨v,fun i => ?_,?_⟩
      · change row i (y-x) ≤ limit i - row i x
        rw [map_sub]
        linarith [hy.1 i]
      · rw [out, show v.val + x = y from sub_add_cancel y x]

theorem positive {N : ℕ} (Q : Set (Display n)) (fin : Q.Finite) (ne : Q.Nonempty)
    (h : Presents (corr n + convexHull ℝ Q) N) (size : u = n / 5) (hu : 128 ≤ u) :
    steps n u * T u ≤ N := by
  simpa using SlqLift.positive (eliminate Q fin ne h) (by simpa using size) hu

def costs (n : ℕ) : Set ℕ :=
  {m | ∃ (Q : Set (Display n)) (p q : ℕ), Q.Finite ∧ Q.Nonempty ∧
    Presents (corr n + convexHull ℝ Q) p ∧ Presents (convexHull ℝ Q) q ∧ m = p + q}

theorem pair {m : ℕ} (h : m ∈ costs n) (size : u = n / 5) (hu : 128 ≤ u) :
    steps n u * T u ≤ m := by
  obtain ⟨Q,p,q,fin,ne,hp,_,rfl⟩ := h
  exact (positive Q fin ne hp size hu).trans (Nat.le_add_right _ _)

#print axioms vertex
#print axioms embedded
#print axioms eliminate
#print axioms positive
#print axioms pair

theorem simplex {Q : Set (Display n)} (fin : Q.Finite) :
    ∃ m, Presents (convexHull ℝ Q) m := by
  classical
  letI := fin.fintype
  let ev (i : Q) : (Q → ℝ) →ₗ[ℝ] ℝ := LinearMap.proj i
  let π : (Q → ℝ) →ₗ[ℝ] Display n := ∑ i : Q, (ev i).smulRight i.val
  refine ⟨_, Presents.mk (fun i => -ev i) (fun _ => 0)
    (fun _ : Unit => ∑ i : Q, ev i) (fun _ => 1) π 0 ?_⟩
  rw [fin.convexHull_eq_image]
  have he : {v | (∀ i, (-ev i) v ≤ 0) ∧ (∀ _ : Unit, (∑ i : Q, ev i) v = 1)} =
      stdSimplex ℝ Q := by
    ext v
    simp [ev, stdSimplex, LinearMap.sum_apply]
  rw [he]
  simp only [add_zero]
  rfl

theorem feasible (n : ℕ) : (costs n).Nonempty := by
  classical
  let Q : Set (Display n) := {0}
  have hQ : Q.Finite := Set.finite_singleton _
  obtain ⟨q,hq⟩ := simplex hQ
  obtain ⟨p,hp⟩ := simplex (Set.finite_range (word (n := n)))
  have eq : corr n + convexHull ℝ Q = corr n := by
    unfold Q
    rw [convexHull_singleton]
    exact add_zero _
  exact ⟨p + q, Q, p, q, hQ, Set.singleton_nonempty _, eq.symm ▸ hp, hq, rfl⟩

def V (n : ℕ) := sInf (costs n)

theorem transfer (size : u = n / 5) (hu : 128 ≤ u) : steps n u * T u ≤ V n :=
  pair (Nat.sInf_mem (feasible n)) size hu

#print axioms simplex
#print axioms feasible
#print axioms transfer
end
end SlqNative
