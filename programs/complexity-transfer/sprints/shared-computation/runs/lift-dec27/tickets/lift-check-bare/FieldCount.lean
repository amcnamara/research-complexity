import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Sigma
import Mathlib.Tactic.Ring

/-! Factor a masked identity through the allowed tags at each physical
term. No disjointness or restriction on the values of the factors. -/
namespace Bare
open Finset Matrix

variable {A V Y I K : Type} [Field K] [Fintype A] [DecidableEq A]
  [Fintype V] [DecidableEq V]

-- The symbol z indexes the constant. Other symbols index point functions.
def atom (z x a : A) : K := if a = z ∨ a = x then 1 else 0
def wt (z : A) (p : A → K) (a : A) : K :=
  if a = z then p z else p a - p z

lemma letter (z x : A) (p : A → K) :
    ∑ a, atom z x a * wt z p a = p x := by
  have h (a : A) : atom z x a * wt z p a =
      (if a = z then p z else 0) + (if a = x then p x - p z else 0) := by
    by_cases e : a = z
    · subst a
      by_cases q : z = x <;> simp [atom, wt, q]
    · by_cases q : a = x
      · subst a
        simp [atom, wt, e]
      · simp [atom, wt, e, q]
  simp only [h, sum_add_distrib]
  simp

def tags (z : A) (S : Finset (Finset V)) : Finset (V → A) :=
  univ.filter fun t => ∃ s ∈ S, ∀ v, v ∉ s → t v = z

def feat (z : A) (x t : V → A) : K := ∏ v, atom z (x v) (t v)
def weight (z : A) (p : V → A → K) (s : Finset V) (t : V → A) : K :=
  ∏ v, wt z (if v ∈ s then p v else fun _ => 1) (t v)

lemma expand (z : A) (S : Finset (Finset V)) (s : Finset V) (hs : s ∈ S)
    (x : V → A) (p : V → A → K) :
    ∑ t ∈ tags z S, feat z x t * weight z p s t = ∏ v ∈ s, p v (x v) := by
  rw [sum_subset (subset_univ (tags z S))]
  · simp only [feat, weight, ← prod_mul_distrib]
    rw [← Fintype.prod_sum (fun v a =>
      atom z (x v) a * wt z (if v ∈ s then p v else fun _ => 1) a)]
    simp_rw [letter]
    simp only [ite_apply, prod_ite_mem, univ_inter]
  · intro t _ ht
    have hh : ¬ ∀ v, v ∉ s → t v = z := fun e =>
      ht (mem_filter.mpr ⟨mem_univ _, s, hs, e⟩)
    push_neg at hh
    obtain ⟨v, hv, hne⟩ := hh
    have hzero : weight z p s t = 0 := by
      exact prod_eq_zero (mem_univ v) (by simp [wt, hv, hne])
    rw [hzero, mul_zero]

variable [Fintype I] [Fintype Y]

/-- A term only needs its polynomial representation on its nonzero
support. An empty S is allowed for an identically vanishing mask. -/
theorem masked (z : A) (W : Matrix (V → A) Y K)
    (f : I → (V → A) → K) (g : I → Y → K)
    (S : I → Finset (Finset V)) (c : I → Finset V → K)
    (p : Y → V → A → K)
    (one : ∀ x y, ∑ i, f i x * g i y = 1)
    (label : ∀ i x y, f i x * g i y ≠ 0 →
      W x y = ∑ s ∈ S i, c i s * ∏ v ∈ s, p y v (x v)) :
    W.rank ≤ ∑ i, (tags z (S i)).card := by
  let Q := (i : I) × ↥(tags z (S i))
  let L : Matrix (V → A) Q K :=
    Matrix.of fun x q => f q.1 x * feat z x q.2.val
  let R : Matrix Q Y K :=
    Matrix.of fun q y => g q.1 y *
      ∑ s ∈ S q.1, c q.1 s * weight z (p y) s q.2.val
  have h : W = L * R := by
    ext x y
    rw [Matrix.mul_apply, Fintype.sum_sigma]
    calc
      W x y = ∑ i, f i x * g i y * W x y := by rw [← sum_mul, one, one_mul]
      _ = _ := by
        apply sum_congr rfl
        intro i _
        simp only [L, R, Matrix.of_apply]
        rw [← Finset.sum_subtype (tags z (S i)) (fun _ => Iff.rfl)
          (fun t => f i x * feat z x t *
            (g i y * ∑ s ∈ S i, c i s * weight z (p y) s t))]
        by_cases hz : f i x * g i y = 0
        · rw [hz, zero_mul]
          symm
          apply sum_eq_zero
          intro t _
          rw [mul_mul_mul_comm, hz, zero_mul]
        rw [label i x y hz]
        simp only [mul_sum]
        rw [sum_comm (s := tags z (S i))]
        apply sum_congr rfl
        intro s hs
        rw [← expand z (S i) s hs x (p y)]
        simp only [mul_sum]
        apply sum_congr rfl
        intro t _
        ring
  rw [h]
  apply (rank_mul_le_left _ _).trans
  apply (rank_le_card_width _).trans
  simp [Q, Fintype.card_sigma]

#print axioms letter
#print axioms expand
#print axioms masked
end Bare
