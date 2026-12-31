import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Data.Fintype.Prod
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- A common cover member for a chain, and the cost of packing intervals.
   The cover is given by finite homogeneous linear tests.  The chain need
   only be nested nonempty cones.  No simplicial or fan assumption. -/
namespace WallFlags
open Finset
variable {B I V : Type} [AddCommGroup V] [Module ℝ V] [Fintype B] [Fintype I]

noncomputable def members (A : B → I → V →ₗ[ℝ] ℝ) (x : V) : Finset B := by
  classical
  exact univ.filter (fun b => ∀ i, 0 ≤ A b i x)

lemma member_iff {A : B → I → V →ₗ[ℝ] ℝ} {x : V} {b : B} :
    b ∈ members A x ↔ ∀ i, 0 ≤ A b i x := by
  classical
  simp [members]

/-- Take a positive step short of the first negative-to-positive crossing. -/
lemma shrink (A : B → I → V →ₗ[ℝ] ℝ) (x y : V) :
    ∃ t : ℝ, 0 < t ∧ members A (x + t • y) ⊆ members A x := by
  classical
  let W (p : B × I) := A p.1 p.2
  let s := univ.filter (fun p => W p x < 0 ∧ 0 < W p y)
  have bound : ∃ t : ℝ, 0 < t ∧ ∀ p ∈ s, t < -W p x / W p y := by
    by_cases h : s.Nonempty
    · obtain ⟨p, hp, hm⟩ := s.exists_min_image (fun q => -W q x / W q y) h
      have hxy : W p x < 0 ∧ 0 < W p y := (mem_filter.mp hp).2
      obtain ⟨t, ht, ht'⟩ := exists_between (div_pos (neg_pos.mpr hxy.1) hxy.2)
      exact ⟨t, ht, fun q hq => ht'.trans_le (hm q hq)⟩
    · exact ⟨1, one_pos, fun p hp => (h ⟨p, hp⟩).elim⟩
  obtain ⟨t, ht, hu⟩ := bound
  refine ⟨t, ht, ?_⟩
  intro b hb
  refine member_iff.mpr ?_
  intro i
  have h := member_iff.mp hb i
  rw [map_add, map_smul, smul_eq_mul] at h
  by_contra hneg
  have hn := lt_of_not_ge hneg
  by_cases hy : 0 < A b i y
  · have a : t < -A b i x / A b i y :=
      hu (b,i) (mem_filter.mpr ⟨mem_univ _, hn, hy⟩)
    linarith [(lt_div_iff₀ hy).mp a]
  · linarith [mul_nonpos_of_nonneg_of_nonpos ht.le (le_of_not_gt hy)]

/-- Move inside S while retaining a subset of the old memberships.
    Every remaining member meets S in a spanning set. -/
theorem refine_at (A : B → I → V →ₗ[ℝ] ℝ) (S : Set V)
    (cone : ∀ x ∈ S, ∀ y ∈ S, ∀ t : ℝ, 0 < t → x + t • y ∈ S)
    {x : V} (hx : x ∈ S) :
    ∃ z ∈ S, members A z ⊆ members A x ∧
      ∀ b ∈ members A z, S ⊆ Submodule.span ℝ {v ∈ S | b ∈ members A v} := by
  classical
  let ok (s : Finset B) := ∃ z ∈ S, members A z = s ∧ s ⊆ members A x
  let pool := univ.filter ok
  have hp : pool.Nonempty := ⟨members A x, mem_filter.mpr
    ⟨mem_univ _, x, hx, rfl, Subset.rfl⟩⟩
  obtain ⟨s, hs, hm⟩ := pool.exists_min_image Finset.card hp
  obtain ⟨z, hz, hzs, hsx⟩ : ok s := (mem_filter.mp hs).2
  subst s
  refine ⟨z, hz, hsx, ?_⟩
  intro b hb y hy
  obtain ⟨t, ht, hsub⟩ := shrink A z y
  have hw := cone z hz y hy t ht
  have hw' : members A (z + t • y) ∈ pool := mem_filter.mpr
    ⟨mem_univ _, _, hw, rfl, Subset.trans hsub hsx⟩
  have he := Finset.eq_of_subset_of_card_le hsub (hm _ hw')
  let L := Submodule.span ℝ {v ∈ S | b ∈ members A v}
  have hz' : z ∈ L := Submodule.subset_span ⟨hz, hb⟩
  have hw'' : z + t • y ∈ L := Submodule.subset_span ⟨hw, he.symm ▸ hb⟩
  have hty : t • y ∈ L := by simpa using L.sub_mem hw'' hz'
  simpa [smul_smul, ht.ne'] using L.smul_mem t⁻¹ hty

theorem one_member (A : B → I → V →ₗ[ℝ] ℝ) (F : ℕ → Set V) (k : ℕ)
    (hne : (F 0).Nonempty)
    (mono : ∀ i < k, F i ⊆ F (i + 1))
    (cone : ∀ i ≤ k, ∀ x ∈ F i, ∀ y ∈ F i, ∀ t : ℝ, 0 < t → x + t • y ∈ F i)
    (cover : ∀ x ∈ F k, (members A x).Nonempty) :
    ∃ b, ∀ i ≤ k, F i ⊆ Submodule.span ℝ {v ∈ F i | b ∈ members A v} := by
  have chain (m : ℕ) (hm : m ≤ k) :
      ∃ z ∈ F m, ∀ b ∈ members A z, ∀ i ≤ m,
        F i ⊆ Submodule.span ℝ {v ∈ F i | b ∈ members A v} := by
    induction m with
    | zero =>
      obtain ⟨x, hx⟩ := hne
      obtain ⟨z, hz, _, hw⟩ := refine_at A _ (cone 0 hm) hx
      exact ⟨z, hz, fun b hb i hi => by
        obtain rfl := Nat.eq_zero_of_le_zero hi
        exact hw b hb⟩
    | succ m ih =>
      obtain ⟨x, hx, hold⟩ := ih (Nat.le_of_succ_le hm)
      obtain ⟨z, hz, hsub, hw⟩ := refine_at A _ (cone (m+1) hm) (mono m hm hx)
      refine ⟨z, hz, ?_⟩
      intro b hb i hi
      rcases Nat.eq_or_lt_of_le hi with rfl | h
      · exact hw b hb
      · exact hold b (hsub hb) i (Nat.le_of_lt_succ h)
  obtain ⟨z, hz, hz'⟩ := chain k le_rfl
  obtain ⟨b, hb⟩ := cover z hz
  exact ⟨b, hz' b hb⟩

#print axioms shrink
#print axioms refine_at
#print axioms one_member
end WallFlags

namespace WallFlags
open Finset

/-- One deletion of one or two bits, given the bound on each fibre. -/
theorem projection_gain {X Y : Type} [Fintype X] [Fintype Y] [DecidableEq Y] (f : X → Y)
    (q : ℕ) (h : ∀ y, 4 * (univ.filter fun x => f x = y).card ≤ 3 * q) :
    4 * Fintype.card X ≤ 3 * q * Fintype.card Y := by
  have e := Finset.sum_fiberwise_of_maps_to
    (s := (univ : Finset X)) (t := (univ : Finset Y))
    (g := f) (fun _ _ => mem_univ _) (fun _ => (1 : ℕ))
  have u := Finset.sum_le_sum (s := univ) (fun y _ => h y)
  rw [← Finset.mul_sum] at u
  simp only [sum_const, smul_eq_mul, mul_one, card_univ] at e
  rw [e, sum_const, card_univ, smul_eq_mul, mul_comm (Fintype.card Y)] at u
  exact u

/-- The numerical implication of iterating the density gain. -/
theorem deletions (j h : ℕ) (hgain : 4 ^ j ≤ 3 ^ j * 2 ^ h) : 2*j ≤ 6*h := by
  by_cases e : j ≤ 3*h
  · omega
  obtain ⟨u, hu⟩ := Nat.exists_eq_add_of_le (le_of_not_ge e)
  have up : 0 < u := by omega
  have le : 3^(3*h) * 2^h ≤ 4^(3*h) := by
    rw [pow_mul, pow_mul, ← mul_pow]
    exact Nat.pow_le_pow_left (by decide) _
  have lt : 3^u < 4^u := Nat.pow_lt_pow_left (by decide) up.ne'
  rw [hu, pow_add, pow_add, mul_right_comm (3^(3*h))] at hgain
  exact False.elim (not_le_of_gt (Nat.mul_lt_mul_of_le_of_lt le lt (by positivity)) hgain)

def crossing (lo hi t : ℕ) : ℝ := if lo ≤ t ∧ t < hi then 1 else 0

lemma count_levels (lo hi N : ℕ) (hl : lo ≤ hi) (hh : hi ≤ N) :
    ∑ t ∈ range N, crossing lo hi t = (hi : ℝ) - lo := by
  have h : (range N).filter (fun t => lo ≤ t ∧ t < hi) = Finset.Ico lo hi := by
    ext t
    simp only [mem_filter, mem_range, mem_Ico]
    omega
  unfold crossing
  rw [← Finset.sum_filter, h, sum_const, Nat.card_Ico, nsmul_eq_mul, mul_one,
      Nat.cast_sub hl]

/-- Unit capacity at just the level cuts bounds the weighted sum.
    The weights need not be nonnegative for this identity-based part. -/
theorem pack {E : Type} [Fintype E] (lo hi : E → ℕ) (N : ℕ) (w : E → ℝ)
    (hl : ∀ i, lo i ≤ hi i) (hh : ∀ i, hi i ≤ N)
    (cap : ∀ t < N, ∑ i, w i * crossing (lo i) (hi i) t ≤ 1) :
    ∑ i, w i * ((hi i : ℝ) - lo i) ≤ (N : ℝ) := by
  simp_rw [fun i => (count_levels (lo i) (hi i) N (hl i) (hh i)).symm, Finset.mul_sum]
  rw [Finset.sum_comm]
  simpa using Finset.sum_le_sum (s := range N) (fun t ht => cap t (mem_range.mp ht))

#print axioms projection_gain
#print axioms deletions
#print axioms count_levels
#print axioms pack
end WallFlags
