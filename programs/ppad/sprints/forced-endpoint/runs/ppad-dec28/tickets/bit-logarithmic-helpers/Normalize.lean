import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite shared cube expansion of reciprocal weights, normalize.md (4).
The order of the tokens is only used to define the coefficients. -/
namespace FirstToken
open Finset Equiv
variable {X : Type*} [LinearOrder X]

noncomputable def win (s : Finset X) (a : X) (p : Perm X) : ℝ := by
  classical
  exact if ∀ x ∈ s, p a ≤ p x then 1 else 0

theorem one (s : Finset X) (hs : s.Nonempty) (p : Perm X) :
    ∑ a ∈ s, win s a p = 1 := by
  classical
  obtain ⟨b, hb, hmin⟩ := exists_min_image s p hs
  rw [sum_eq_single_of_mem b hb]
  · unfold win
    exact if_pos hmin
  · intro a ha ne
    unfold win
    apply if_neg
    intro h
    exact ne (p.injective (le_antisymm (h _ hb) (hmin _ ha)))

variable [Fintype X]

theorem same {s : Finset X} {a b : X} (ha : a ∈ s) (hb : b ∈ s) :
    ∑ p : Perm X, win s a p = ∑ p : Perm X, win s b p := by
  classical
  have keep (x : X) (hx : x ∈ s) : swap a b x ∈ s := by
    rw [swap_apply_def]
    split_ifs <;> assumption
  let e : Perm X ≃ Perm X := {
    toFun := fun p => (swap a b).trans p
    invFun := fun p => (swap a b).trans p
    left_inv := by intro p; ext x; simp
    right_inv := by intro p; ext x; simp
  }
  rw [← e.sum_comp (win s b)]
  apply sum_congr rfl
  intro p _
  have eq : (∀ x ∈ s, p a ≤ p x) ↔ ∀ x ∈ s, e p b ≤ e p x := by
    simp only [e, coe_fn_mk, trans_apply, swap_apply_right]
    constructor
    · exact fun h x hx => h _ (keep x hx)
    · intro h x hx
      simpa using h _ (keep x hx)
  unfold win
  by_cases h : ∀ x ∈ s, p a ≤ p x
  · rw [if_pos h, if_pos (eq.mp h)]
  · rw [if_neg h, if_neg (mt eq.mpr h)]

theorem uniform {s : Finset X} {a : X} (ha : a ∈ s) :
    (s.card : ℝ) * (∑ p : Perm X, win s a p) = (Fintype.card (Perm X) : ℝ) := by
  calc
    _ = ∑ _i ∈ s, ∑ p : Perm X, win s a p := by simp
    _ = ∑ i ∈ s, ∑ p : Perm X, win s i p :=
      sum_congr rfl fun _ h => same ha h
    _ = _ := by
      rw [sum_comm]
      simp_rw [one s ⟨a,ha⟩]
      simp

variable {J : Type*} [Fintype J] [DecidableEq J]

noncomputable def mask (a : X) (block : J → Finset X) (p : Perm X) : Finset J := by
  classical
  exact univ.filter fun j => ∃ x ∈ block j, p x < p a

noncomputable def coeff (a : X) (block : J → Finset X) (u : Finset J) : ℝ :=
  (∑ p : Perm X, if mask a block p = u then (1 : ℝ) else 0) / Fintype.card (Perm X)

theorem positive (a : X) (block : J → Finset X) (u : Finset J) :
    0 ≤ coeff a block u := by
  unfold coeff
  apply div_nonneg _ (by positivity)
  exact sum_nonneg fun _ _ => by split <;> simp

theorem compress (a : X) (block : J → Finset X) (f : Finset J → ℝ) :
    ∑ u : Finset J, coeff a block u * f u =
    (∑ p : Perm X, f (mask a block p)) / Fintype.card (Perm X) := by
  simp_rw [coeff, div_mul_eq_mul_div]
  simp only [div_eq_mul_inv]
  rw [← sum_mul]
  congr 1
  simp_rw [sum_mul]
  rw [sum_comm]
  simp

theorem mass (a : X) (block : J → Finset X) :
    ∑ u : Finset J, coeff a block u = 1 := by
  have h := compress a block (fun _ => 1)
  have nz : (Fintype.card (Perm X) : ℝ) ≠ 0 := by positivity
  simpa [div_self nz] using h

omit [Fintype X] in
theorem wins (a : X) (block : J → Finset X) (active : Finset J) (p : Perm X) :
    (if Disjoint (mask a block p) active then (1 : ℝ) else 0) =
      win (insert a (active.biUnion block)) a p := by
  classical
  have iff : Disjoint (mask a block p) active ↔
      ∀ x ∈ insert a (active.biUnion block), p a ≤ p x := by
    rw [Finset.disjoint_left]
    constructor
    · intro h x hx
      rcases mem_insert.mp hx with rfl | hx
      · exact le_rfl
      obtain ⟨j,hj,hx⟩ := mem_biUnion.mp hx
      exact le_of_not_gt fun lt => h (mem_filter.mpr ⟨mem_univ _, x, hx, lt⟩) hj
    · intro h j hj ha
      obtain ⟨x,hx,lt⟩ := (mem_filter.mp hj).2
      exact (not_lt_of_ge (h x (mem_insert_of_mem (mem_biUnion.mpr ⟨j,ha,hx⟩)))) lt
  unfold win
  by_cases h : Disjoint (mask a block p) active
  · rw [if_pos h, if_pos (iff.mp h)]
  · rw [if_neg h, if_neg (mt iff.mpr h)]

theorem reciprocal (a : X) (block : J → Finset X) (active : Finset J) :
    ((insert a (active.biUnion block)).card : ℝ) *
      (∑ u : Finset J, coeff a block u * (if Disjoint u active then 1 else 0)) = 1 := by
  rw [compress a block (fun u => if Disjoint u active then 1 else 0)]
  simp_rw [wins]
  rw [← mul_div_assoc, uniform (mem_insert_self _ _), div_self]
  positivity

/-- On one input d already includes each source and path indicator.
Only the common selected sign survives. The token count is the odd magnitude. -/
theorem normalized {I : Type*} [Fintype I] (d : I → ℝ) (s : ℝ) (hs : s*s = 1)
    (a : X) (block : J → Finset X) (active : Finset J)
    (total : (∑ i, d i) = s * (insert a (active.biUnion block)).card) :
    (∑ i, ∑ u : Finset J, (s*d i) *
      (coeff a block u * (if Disjoint u active then 1 else 0))) = 1 := by
  simp_rw [← mul_sum]
  rw [← sum_mul, ← mul_sum, total, ← mul_assoc, hs, one_mul]
  exact reciprocal a block active

/-- Count both signs even though at most one of them contributes. -/
theorem charge (d : ℝ) (a : X) (block : J → Finset X) :
    ∑ u : Finset J, (|d * coeff a block u| + |(-d) * coeff a block u|) = 2*|d| := by
  simp_rw [abs_mul, abs_neg, abs_of_nonneg (positive a block _)]
  rw [sum_add_distrib, ← mul_sum, mass, mul_one, two_mul]

#print axioms normalized
#print axioms charge
#print axioms one
#print axioms same
#print axioms uniform
#print axioms positive
#print axioms compress
#print axioms mass
#print axioms wins
#print axioms reciprocal
end FirstToken
