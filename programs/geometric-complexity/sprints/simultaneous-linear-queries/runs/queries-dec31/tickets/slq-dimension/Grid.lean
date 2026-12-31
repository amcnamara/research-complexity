import Mathlib.Algebra.Polynomial.Taylor
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max

open Polynomial Finset

/- Grid interpolation for ordinary monomial expansions, with a simultaneous
   bound on the orders of a surviving mixed Taylor coefficient. -/
namespace CommonList
variable {F : Type*} [Field F]

lemma oneJet (A : Finset F) (hA : A.Nonempty) (p : F[X]) (hp : p ≠ 0) :
    ∃ x ∈ A, ∃ r : ℕ, r * A.card ≤ p.natDegree ∧ (taylor x p).coeff r ≠ 0 := by
  classical
  have small : ∃ x ∈ A, rootMultiplicity x p * A.card ≤ p.natDegree := by
    obtain ⟨x,hx,hmin⟩ := A.exists_min_image (fun y => rootMultiplicity y p) hA
    refine ⟨x,hx,?_⟩
    calc
      _ = ∑ _y ∈ A, rootMultiplicity x p := by simp [Nat.mul_comm]
      _ ≤ ∑ y ∈ A, p.roots.count y := sum_le_sum fun y hy => by
        rw [count_roots]
        exact hmin y hy
      _ ≤ ∑ y ∈ A ∪ p.roots.toFinset, p.roots.count y :=
        sum_le_sum_of_subset (subset_union_left)
      _ = p.roots.card := Multiset.sum_count_eq_card fun _ hy =>
        mem_union_right _ (Multiset.mem_toFinset.mpr hy)
      _ ≤ p.natDegree := card_roots' p
  obtain ⟨x,hx,hb⟩ := small
  refine ⟨x,hx,?_⟩
  by_contra! h
  have hdvd : X ^ (rootMultiplicity x p + 1) ∣ taylor x p := by
    apply X_pow_dvd_iff.mpr
    intro i hi
    exact h i ((Nat.mul_le_mul_right _ (Nat.le_of_lt_succ hi)).trans hb)
  obtain ⟨q,hq⟩ := hdvd
  have he : rootMultiplicity x p + 1 ≤ rootMultiplicity x p := by
    apply (le_rootMultiplicity_iff hp).mpr
    refine ⟨taylor (-x) q, ?_⟩
    have ht := congrArg (taylor (-x)) hq
    rw [taylor_taylor, neg_add_cancel, taylor_zero, taylor_mul] at ht
    simpa only [taylor_apply, pow_comp, X_comp, C_neg, sub_eq_add_neg] using ht
  exact Nat.not_succ_le_self _ he

variable {σ ι : Type*}

/-- Coefficient at multi-index r in the expansion at x of the given monomial sum. -/
noncomputable def jet (s : Finset σ) (t : Finset ι) (c : ι → F) (e : ι → σ → ℕ)
    (x : σ → F) (r : σ → ℕ) : F :=
  ∑ i ∈ t, c i * ∏ j ∈ s, ((X + C (x j)) ^ e i j).coeff (r j)

theorem gridJet (A : Finset F) (hA : A.Nonempty) (s : Finset σ)
    (t : Finset ι) (c : ι → F) (e : ι → σ → ℕ)
    (ht : t.Nonempty) (hc : ∀ i ∈ t, c i ≠ 0)
    (hi : ∀ i ∈ t, ∀ k ∈ t, (∀ j ∈ s, e i j = e k j) → i = k) :
    ∃ i ∈ t, ∃ x r, (∀ j ∈ s, x j ∈ A ∧ r j * A.card ≤ e i j) ∧
      jet s t c e x r ≠ 0 := by
  classical
  induction s using Finset.induction_on generalizing t with
  | empty =>
    obtain ⟨i,hit⟩ := ht
    refine ⟨i,hit,fun _ => 0,fun _ => 0,by simp,?_⟩
    have ht' : t = {i} := Finset.eq_singleton_iff_unique_mem.mpr
      ⟨hit,fun k hk => hi k hk i hit (by simp)⟩
    simpa [jet,ht'] using hc i hit
  | @insert a s ha ih =>
    obtain ⟨l,hl,hmax⟩ := t.exists_max_image (fun i => e i a) ht
    let u := t.filter fun i => e i a = e l a
    have sub : u ⊆ t := filter_subset _ _
    have hu : u.Nonempty := ⟨l,mem_filter.mpr ⟨hl,rfl⟩⟩
    have inj : ∀ i ∈ u, ∀ k ∈ u, (∀ j ∈ s, e i j = e k j) → i = k := by
      intro i hi' k hk he
      apply hi i (sub hi') k (sub hk)
      intro j hj
      rcases mem_insert.mp hj with rfl | hj
      · exact (mem_filter.mp hi').2.trans (mem_filter.mp hk).2.symm
      · exact he j hj
    obtain ⟨i,hit,x,r,hxr,hj⟩ := ih u hu (fun k hk => hc k (sub hk)) inj
    let b := fun k => c k * ∏ j ∈ s, ((X + C (x j)) ^ e k j).coeff (r j)
    let p : F[X] := ∑ k ∈ t, monomial (e k a) (b k)
    have hp : p ≠ 0 := by
      have hlead : p.coeff (e l a) = jet s u c e x r := by
        simp only [p, finset_sum_coeff, coeff_monomial, jet, u, sum_filter, b]
      intro hz
      exact hj (by rw [← hlead,hz,coeff_zero])
    have hd : p.natDegree ≤ e l a :=
      natDegree_sum_le_of_forall_le t _ fun k hk =>
        (natDegree_monomial_le _).trans (hmax k hk)
    obtain ⟨y,hy,m,hm,hne⟩ := oneJet A hA p hp
    let x' := Function.update x a y
    let r' := Function.update r a m
    have xe (j) (hj : j ∈ s) : x' j = x j :=
      Function.update_of_ne (ne_of_mem_of_not_mem hj ha) _ _
    have re (j) (hj : j ∈ s) : r' j = r j :=
      Function.update_of_ne (ne_of_mem_of_not_mem hj ha) _ _
    refine ⟨i,sub hit,x',r',?_,?_⟩
    · intro j h
      rcases mem_insert.mp h with rfl | h
      · simpa only [x',r',Function.update_self,(mem_filter.mp hit).2] using
          And.intro hy (hm.trans hd)
      · rw [xe j h,re j h]
        exact hxr j h
    · suffices jet (insert a s) t c e x' r' = (taylor y p).coeff m by rwa [this]
      simp only [jet, prod_insert ha, p, map_sum, finset_sum_coeff, taylor_monomial, coeff_C_mul]
      apply sum_congr rfl
      intro k _
      have eq : (∏ j ∈ s, ((X + C (x' j)) ^ e k j).coeff (r' j)) =
          ∏ j ∈ s, ((X + C (x j)) ^ e k j).coeff (r j) := by
        apply prod_congr rfl
        intro j h
        rw [xe j h,re j h]
      rw [eq]
      simp only [x',r',Function.update_self,b,mul_assoc,mul_comm,mul_left_comm]

/-- A bound applying to every grid jet also applies to one of these small jets. -/
theorem orderBound (A : Finset F) (hA : A.Nonempty) (s : Finset σ)
    (t : Finset ι) (c : ι → F) (e : ι → σ → ℕ)
    (ht : t.Nonempty) (hc : ∀ i ∈ t, c i ≠ 0)
    (hi : ∀ i ∈ t, ∀ k ∈ t, (∀ j ∈ s, e i j = e k j) → i = k)
    (d m : ℕ) (hd : ∀ i ∈ t, ∑ j ∈ s, e i j ≤ d)
    (hm : ∀ x r, (∀ j ∈ s, x j ∈ A) → jet s t c e x r ≠ 0 → m ≤ ∑ j ∈ s, r j) :
    m * A.card ≤ d := by
  obtain ⟨i,hit,x,r,hxr,hj⟩ := gridJet A hA s t c e ht hc hi
  apply (Nat.mul_le_mul_right _ (hm x r (fun j h => (hxr j h).1) hj)).trans
  rw [Finset.sum_mul]
  exact (sum_le_sum fun j h => (hxr j h).2).trans (hd i hit)

/-- Individual degree suffices even when the total degree exceeds the alphabet size. -/
theorem boxHit (A : Finset F) (hA : A.Nonempty) (s : Finset σ)
    (t : Finset ι) (c : ι → F) (e : ι → σ → ℕ)
    (ht : t.Nonempty) (hc : ∀ i ∈ t, c i ≠ 0)
    (hi : ∀ i ∈ t, ∀ k ∈ t, (∀ j ∈ s, e i j = e k j) → i = k)
    (hd : ∀ i ∈ t, ∀ j ∈ s, e i j < A.card) :
    ∃ x : σ → F, (∀ j ∈ s, x j ∈ A) ∧ (∑ i ∈ t, c i * ∏ j ∈ s, x j ^ e i j) ≠ 0 := by
  obtain ⟨i,hit,x,r,hxr,hj⟩ := gridJet A hA s t c e ht hc hi
  refine ⟨x,fun j h => (hxr j h).1,?_⟩
  suffices jet s t c e x r = ∑ k ∈ t, c k * ∏ j ∈ s, x j ^ e k j by rwa [← this]
  apply sum_congr rfl
  intro k _
  congr 1
  apply prod_congr rfl
  intro j h
  have hz : r j = 0 := by
    by_contra hn
    have hh := Nat.mul_le_mul_right A.card (Nat.one_le_iff_ne_zero.mpr hn)
    rw [one_mul] at hh
    exact not_le.mpr (hd i hit j h) (hh.trans (hxr j h).2)
  rw [hz,← Polynomial.constantCoeff_apply]
  rw [map_pow,map_add,constantCoeff_apply,constantCoeff_apply,coeff_X_zero,coeff_C_zero,zero_add]

#print axioms oneJet
#print axioms gridJet
#print axioms orderBound
#print axioms boxHit
end CommonList
