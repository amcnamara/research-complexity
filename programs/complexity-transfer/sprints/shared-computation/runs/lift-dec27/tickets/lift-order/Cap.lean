import Rows

/-! Adaptive order cap for arbitrary restricted rows.
The notation and the maximum-fiber proof are adapted from lift-localize,
Rows.lean, at 4b97a4a662721f65f5d7e658a887d7d958346c74.
All masses are ambient. The capacity factor below includes the domain mass. -/
namespace OrderCap
open Finset Localize

variable {I M : Type} [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M]
variable {X U : Finset (Row I M)} {k t l : ℕ} {r b : ℚ}

/-- A projection bound on the original domain, only through order k. -/
def Limited (X : Finset (Row I M)) (k : ℕ) (b : ℚ) : Prop :=
  ∀ J : Finset I, J.card ≤ k → ∀ a,
    mass (fiber X J a) * (Fintype.card M : ℚ)^J.card ≤ b

/-- The retained law only has to pass tests on at most l fresh letters. -/
def Fresh (A : Finset (Row I M)) (J : Finset I) (l : ℕ) (r : ℚ) : Prop :=
  ∀ K : Finset I, K.card ≤ l → Disjoint J K → ∀ a,
    mass (fiber A K a) * r^K.card ≤ mass A

theorem extract (lim : Limited X k b) (sub : U ⊆ X)
    (cap : t + l ≤ k + 1) (hr : 0 ≤ r) (hm : r ≤ Fintype.card M)
    {δ : ℚ} (hd : 0 ≤ δ) (scale0 : r^t ≤ δ*(Fintype.card M : ℚ)^t)
    (large : b * δ < mass U) (hb : 0 ≤ b) :
    ∃ (A : Finset (Row I M)) (J : Finset I), A.Nonempty ∧ A ⊆ U ∧ J.card < t ∧
      Fixed A J ∧ Fresh A J l r := by
  classical
  have pos := (mul_nonneg hb hd).trans_lt large
  obtain ⟨x,_⟩ := has_point pos
  let options := (univ : Finset (Finset I)).filter
    (fun J => J.card ≤ k ∧ ∃ a, mass U ≤ mass (fiber U J a) * r^J.card)
  have base : ∅ ∈ options :=
    mem_filter.mpr ⟨mem_univ _, by simp, x, by simp [fiber]⟩
  obtain ⟨J,hJ,hmax⟩ := exists_max_image options Finset.card ⟨∅,base⟩
  obtain ⟨bound,a,ha⟩ := (mem_filter.mp hJ).2
  let A := fiber U J a
  have ha0 : 0 < mass A := by
    by_contra bad
    exact not_le.mpr (pos.trans_le ha)
      (mul_nonpos_of_nonpos_of_nonneg (le_of_not_gt bad) (pow_nonneg hr _))
  have small : J.card < t := by
    by_contra bad
    have inside : A ⊆ fiber X J a := by
      intro z hz
      exact mem_filter.mpr ⟨sub (mem_filter.mp hz).1,(mem_filter.mp hz).2⟩
    have upper := (mul_le_mul_of_nonneg_right (mono inside)
      (show 0 ≤ (Fintype.card M : ℚ)^J.card by positivity)).trans (lim J bound a)
    apply not_le.mpr (large.trans_le ha)
    calc
      _ ≤ mass A * (δ * (Fintype.card M : ℚ)^J.card) :=
        mul_le_mul_of_nonneg_left (scale hr hm scale0 (le_of_not_gt bad)) ha0.le
      _ = (mass A * (Fintype.card M : ℚ)^J.card) * δ := by ring
      _ ≤ b * δ := mul_le_mul_of_nonneg_right upper hd
  refine ⟨A,J,has_point ha0, filter_subset _ _, small, ?_, ?_⟩
  · intro u hu v hv i hi
    exact ((mem_filter.mp hu).2 i hi).trans ((mem_filter.mp hv).2 i hi).symm
  · intro K hk dis c
    by_cases e : K = ∅
    · simp [e,fiber]
    by_contra bad
    let d : Row I M := fun i => if i ∈ J then a i else c i
    have inc : fiber A K c ⊆ fiber U (J ∪ K) d := by
      intro u hu
      obtain ⟨huA,huK⟩ := mem_filter.mp hu
      obtain ⟨huU,huJ⟩ := mem_filter.mp huA
      refine mem_filter.mpr ⟨huU,?_⟩
      intro i hi
      by_cases ij : i ∈ J
      · simpa [d,ij] using huJ i ij
      · simpa [d,ij] using huK i ((mem_union.mp hi).resolve_left ij)
    have bigger : J ∪ K ∈ options := by
      refine mem_filter.mpr ⟨mem_univ _, ?_, d, ha.trans ?_⟩
      · rw [card_union_of_disjoint dis]
        omega
      · rw [card_union_of_disjoint dis, add_comm, pow_add, ← mul_assoc]
        exact mul_le_mul_of_nonneg_right ((le_of_not_ge bad).trans
          (mul_le_mul_of_nonneg_right (mono inc) (pow_nonneg hr _))) (pow_nonneg hr _)
    have h := hmax _ bigger
    rw [card_union_of_disjoint dis] at h
    have := card_pos.mpr (nonempty_iff_ne_empty.mpr e)
    omega

/-- Remove one small exceptional set at a physical vertex. -/
theorem clean (lim : Limited X k b) (sub : U ⊆ X)
    (cap : t + l ≤ k + 1) (hr : 0 ≤ r) (hm : r ≤ Fintype.card M)
    {δ : ℚ} (hd : 0 ≤ δ) (scale0 : r^t ≤ δ*(Fintype.card M : ℚ)^t) (hb : 0 ≤ b) :
    ∃ E : Finset (Row I M), E ⊆ U ∧ mass E ≤ b * δ ∧ ∀ x ∈ U, x ∉ E →
      ∃ (A : Finset (Row I M)) (J : Finset I), x ∈ A ∧ A ⊆ U ∧ J.card < t ∧
        Fixed A J ∧ Fresh A J l r := by
  classical
  let ok := fun x => ∃ (A : Finset (Row I M)) (J : Finset I),
    x ∈ A ∧ A ⊆ U ∧ J.card < t ∧ Fixed A J ∧ Fresh A J l r
  let E := U.filter (fun x => ¬ok x)
  have hE : E ⊆ U := filter_subset _ _
  refine ⟨E,hE,?_,fun x hx he => by
    by_contra bad
    exact he (mem_filter.mpr ⟨hx,bad⟩)⟩
  by_contra! big
  obtain ⟨A,J,⟨x,hx⟩,s,j,f,a⟩ := extract lim (hE.trans sub) cap hr hm hd scale0 big hb
  exact (mem_filter.mp (s hx)).2 ⟨A,J,hx,s.trans hE,j,f,a⟩

#print axioms OrderCap.clean
end OrderCap
