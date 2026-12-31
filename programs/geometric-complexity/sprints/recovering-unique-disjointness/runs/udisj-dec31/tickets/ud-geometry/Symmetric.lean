import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Finite counting version of the symmetric rank estimate in selection.md.
   X is the space of forms under test. A finite index may repeat a draw.
   The readouts g i evaluate the difference at the ith centered vector. -/
namespace CorrelationFace
open Module LinearMap
open scoped Classical

variable {ι X Y : Type*}
  [AddCommGroup X] [Module ℝ X] [FiniteDimensional ℝ X]
  [AddCommGroup Y] [Module ℝ Y]

/-- Killing a column costs at most its rank, and reduces the sum of
    ranks over all the columns that detect it, by symmetry. -/
theorem aggregate (B : Finset ι) (f : ι → X →ₗ[ℝ] Y) (g : ι → Y →ₗ[ℝ] ℝ)
    (R p : ℕ) (hp : 0 < p) (bound : ∀ j ∈ B, finrank ℝ (range (f j)) ≤ R)
    (symm : ∀ i j x, g i (f j x) = g j (f i x))
    (detect : ∀ x : X, x ≠ 0 → ∃ j ∈ B, p ≤ (B.filter fun i => g i (f j x) ≠ 0).card)
    (L : Submodule ℝ X) :
    p * finrank ℝ L ≤ R * ∑ i ∈ B, finrank ℝ (L.map (f i)) := by
  induction h : finrank ℝ L using Nat.strong_induction_on generalizing L with
  | h n ih =>
    by_cases bot : L = ⊥
    · subst L
      simp only [finrank_bot] at h
      rw [← h]
      simp
    obtain ⟨x,hx,hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot bot
    obtain ⟨j,hj,hsize⟩ := detect x hx0
    have hxj : f j x ≠ 0 := by
      intro hz
      simp [hz] at hsize
      omega
    let L' := L ⊓ ker (f j)
    have sub : L' < L := lt_iff_le_not_le.mpr ⟨inf_le_left, fun hl =>
      hxj (mem_ker.mp ((Submodule.mem_inf.mp (hl hx)).2))⟩
    have lt : finrank ℝ L' < n := h ▸ Submodule.finrank_lt_finrank_of_lt sub
    have cost : n ≤ finrank ℝ L' + R := by
      have hu := Submodule.finrank_sup_add_finrank_inf_eq L (ker (f j))
      have hv := Submodule.finrank_le (L ⊔ ker (f j))
      have hw := (f j).finrank_range_add_finrank_ker
      have hb := bound j hj
      change n ≤ finrank ℝ ↥(L ⊓ ker (f j) : Submodule ℝ X) + R
      omega
    have paid : (∑ i ∈ B, finrank ℝ (L'.map (f i))) + p ≤
        ∑ i ∈ B, finrank ℝ (L.map (f i)) := by
      refine (Nat.add_le_add_left hsize _).trans ?_
      rw [← Nat.cast_id (B.filter _).card, ← Finset.sum_boole, ← Finset.sum_add_distrib]
      refine Finset.sum_le_sum fun i _ => ?_
      have inc : L'.map (f i) ≤ L.map (f i) := Submodule.map_mono sub.le
      split
      next hn =>
        apply Submodule.finrank_lt_finrank_of_lt
        refine lt_iff_le_not_le.mpr ⟨inc, fun ge => ?_⟩
        obtain ⟨y,hy,eq⟩ := ge (show f i x ∈ L.map (f i) from ⟨x,hx,rfl⟩)
        have zero := mem_ker.mp (Submodule.mem_inf.mp hy).2
        apply hn
        rw [symm i j x, ← eq, ← symm i j y, zero, map_zero]
      next => simpa using Submodule.finrank_mono inc
    have step := ih _ lt L' rfl
    calc
      p * n ≤ p * (finrank ℝ L' + R) := Nat.mul_le_mul_left _ cost
      _ = p * finrank ℝ L' + R * p := by rw [Nat.mul_add, Nat.mul_comm p R]
      _ ≤ R * (∑ i ∈ B, finrank ℝ (L'.map (f i))) + R * p := Nat.add_le_add_right step _
      _ ≤ _ := by rw [← Nat.mul_add]; exact Nat.mul_le_mul_left R paid

private theorem differenceRank (u v : X →ₗ[ℝ] Y) :
    finrank ℝ (range (u - v)) ≤ finrank ℝ (range u) + finrank ℝ (range v) := by
  have le : range (u - v) ≤ range u ⊔ range v := by
    rintro _ ⟨x, rfl⟩
    exact (range u ⊔ range v).sub_mem
      ((show range u ≤ range u ⊔ range v from le_sup_left) ⟨x,rfl⟩)
      ((show range v ≤ range u ⊔ range v from le_sup_right) ⟨x,rfl⟩)
  exact (Submodule.finrank_mono le).trans ((Nat.le_add_right _ _).trans_eq
    (Submodule.finrank_sup_add_finrank_inf_eq (range u) (range v)))

/-- Given symmetry and enough two-sided detections for every center,
    at least p draws have rank above q. The common offset cancels. -/
theorem escape [Fintype ι] (T : ι → X →ₗ[ℝ] Y) (p q : ℕ)
    (hp : 0 < p) (enough : 2 * p ≤ Fintype.card ι)
    (gap : (q + q) * (Fintype.card ι * (q + q)) < p * finrank ℝ X)
    (center : ∀ a : ι, ∃ g : ι → Y →ₗ[ℝ] ℝ,
      (∀ i j x, g i ((T j - T a) x) = g j ((T i - T a) x)) ∧
      (∀ x : X, x ≠ 0 → 2 * p ≤ (Finset.univ.filter fun j =>
        2 * p ≤ (Finset.univ.filter fun i => g i ((T j - T a) x) ≠ 0).card).card)) :
    p ≤ (Finset.univ.filter fun i => q < finrank ℝ (range (T i))).card := by
  by_contra! fail
  let B := Finset.univ.filter fun i => finrank ℝ (range (T i)) ≤ q
  have count : Fintype.card ι < B.card + p := by
    have partition := Finset.filter_card_add_filter_neg_card_eq_card
      (s := Finset.univ) (fun i => finrank ℝ (range (T i)) ≤ q)
    simp only [not_le, Finset.card_univ] at partition
    unfold B
    omega
  have keep (s : Finset ι) (hs : 2*p ≤ s.card) : p ≤ (s ∩ B).card := by
    have h := Finset.card_union_add_card_inter s B
    have k := Finset.card_le_univ (s ∪ B)
    omega
  obtain ⟨a,ha⟩ := Finset.card_pos.mp (show 0 < B.card by omega)
  obtain ⟨g,hsymm,hseen⟩ := center a
  let f := fun i => T i - T a
  have bounds (j) (hj : j ∈ B) : finrank ℝ (range (f j)) ≤ q + q :=
    (differenceRank (T j) (T a)).trans
      (Nat.add_le_add (Finset.mem_filter.mp hj).2 (Finset.mem_filter.mp ha).2)
  have detect : ∀ x : X, x ≠ 0 → ∃ j ∈ B, p ≤ (B.filter fun i => g i (f j x) ≠ 0).card := by
    intro x hx
    obtain ⟨j,hj⟩ := Finset.card_pos.mp (hp.trans_le (keep _ (hseen x hx)))
    obtain ⟨he,hb⟩ := Finset.mem_inter.mp hj
    refine ⟨j,hb,(keep _ (Finset.mem_filter.mp he).2).trans (Finset.card_le_card ?_)⟩
    intro i hi
    obtain ⟨h1,h2⟩ := Finset.mem_inter.mp hi
    exact Finset.mem_filter.mpr ⟨h2,(Finset.mem_filter.mp h1).2⟩
  have paid := aggregate B f g (q+q) p hp bounds hsymm detect ⊤
  rw [finrank_top] at paid
  apply not_le_of_gt gap
  refine paid.trans (Nat.mul_le_mul_left _ ?_)
  calc
    _ ≤ ∑ _i ∈ B, (q+q) := Finset.sum_le_sum fun i hi => by
      refine le_trans (Submodule.finrank_mono ?_) (bounds i hi)
      rintro _ ⟨x,_,rfl⟩
      exact ⟨x,rfl⟩
    _ = B.card * (q+q) := by simp
    _ ≤ _ := Nat.mul_le_mul_right _ (Finset.card_le_univ B)

/-- The symmetric rank lemma for finite lists drawn with multiplicity.
    Each affine hyperplane misses at least 2p draws. T may contain
    any offset A independent of the draw. -/
theorem symmetricRank [Fintype ι] {E : Type*} [AddCommGroup E] [Module ℝ E]
    (p q : ℕ) (hp : 0 < p) (enough : 2 * p ≤ Fintype.card ι)
    (gap : (q + q) * (Fintype.card ι * (q + q)) < p * finrank ℝ X)
    (v : ι → E)
    (spread : ∀ l : E →ₗ[ℝ] ℝ, l ≠ 0 → ∀ c : ℝ,
      2 * p ≤ (Finset.univ.filter fun i => l (v i) ≠ c).card)
    (S : X →ₗ[ℝ] E →ₗ[ℝ] E →ₗ[ℝ] ℝ) (faithful : Function.Injective S)
    (symmetric : ∀ x u w, S x u w = S x w u)
    (J : (E →ₗ[ℝ] ℝ) →ₗ[ℝ] Y) (injective : Function.Injective J)
    (A : X →ₗ[ℝ] Y) (T : ι → X →ₗ[ℝ] Y)
    (model : ∀ i x, T i x = A x + J (S x (v i))) :
    p ≤ (Finset.univ.filter fun i => q < finrank ℝ (range (T i))).card := by
  apply escape T p q hp enough gap
  intro a
  obtain ⟨P,hP⟩ := J.exists_leftInverse_of_injective (ker_eq_bot.mpr injective)
  have left : ∀ l, P (J l) = l := fun l => LinearMap.congr_fun hP l
  let g : ι → Y →ₗ[ℝ] ℝ := fun i =>
    { toFun := fun y => P y (v i - v a)
      map_add' := by intros; simp
      map_smul' := by intros; simp }
  have value (i j : ι) (x : X) :
      g i ((T j - T a) x) = S x (v j - v a) (v i - v a) := by
    change P ((T j - T a) x) (v i - v a) = _
    rw [sub_apply, model, model, add_sub_add_left_eq_sub, ← map_sub, ← map_sub, left]
  refine ⟨g, fun i j x => ?_, ?_⟩
  · rw [value, value, symmetric]
  intro x hx
  obtain ⟨w,hw⟩ : ∃ w, S x w ≠ 0 := by
    apply not_forall.mp
    intro h
    apply hx
    apply faithful
    ext u z
    simp [h]
  refine (spread (S x w) hw (S x w (v a))).trans (Finset.card_le_card ?_)
  intro j hj
  have diff := (Finset.mem_filter.mp hj).2
  have nz : S x (v j - v a) ≠ 0 := by
    intro h
    apply diff
    apply sub_eq_zero.mp
    rw [← map_sub, symmetric, h]
    rfl
  refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
  refine (spread _ nz (S x (v j - v a) (v a))).trans (Finset.card_le_card ?_)
  intro i hi
  refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
  rw [value, map_sub (S x (v j - v a))]
  exact sub_ne_zero.mpr (Finset.mem_filter.mp hi).2

#print axioms aggregate
#print axioms escape
#print axioms symmetricRank
end CorrelationFace
