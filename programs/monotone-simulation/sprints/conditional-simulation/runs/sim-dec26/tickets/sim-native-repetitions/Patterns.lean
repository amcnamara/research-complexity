import Mathlib.Data.Fintype.Powerset
import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Algebra.Defs
import Mathlib.Tactic.Positivity

/-! Counting what a physical clique can certify in a repeated placement. -/
namespace NativePatterns
open Finset

/-- A clique witnessing a pivotal positive input uses at least one link
of the deleted label. No choice of a common link across inputs is needed. -/
theorem pivotal {E P : Type*} (allowed : (P → Prop) → Prop)
    (label : P → P → E → Prop) (x : E → Prop) (e : E)
    (kill : ¬ ∃ w : P → Prop, allowed w ∧
      ∀ p q i, w p → w q → label p q i → x i ∧ i ≠ e)
    (w : P → Prop) (hw : allowed w)
    (hx : ∀ p q i, w p → w q → label p q i → x i) :
    ∃ p q, w p ∧ w q ∧ label p q e := by
  by_contra none
  apply kill
  refine ⟨w, hw, ?_⟩
  intro p q i hp hq hl
  refine ⟨hx p q i hp hq hl, ?_⟩
  rintro rfl
  exact none ⟨p, q, hp, hq, hl⟩

/-- Keeping the old weight fixed by adding an unused filler link f
does not invalidate any witness that survived deletion of e. -/
theorem exchange {E P : Type*} (allowed : (P → Prop) → Prop)
    (label : P → P → E → Prop) (x : E → Prop) (e f : E)
    (kill : ¬ ∃ w : P → Prop, allowed w ∧
      ∀ p q i, w p → w q → label p q i → (x i ∧ i ≠ e) ∨ i = f)
    (w : P → Prop) (hw : allowed w)
    (hx : ∀ p q i, w p → w q → label p q i → x i) :
    ∃ p q, w p ∧ w q ∧ label p q e := by
  refine pivotal allowed label x e ?_ w hw hx
  rintro ⟨z, hz, ok⟩
  exact kill ⟨z, hz, fun p q i hp hq hl => Or.inl (ok p q i hp hq hl)⟩

/-- With two links and joint coverage on a quarter of the tests, at
least one link fires in at least an eighth of all tests. -/
theorem frequent {X : Type*} [Fintype X] [DecidableEq X] (both first second : Finset X)
    (hsize : Fintype.card X ≤ 4 * both.card) (hcov : both ⊆ first ∪ second) :
    Fintype.card X ≤ 8 * first.card ∨ Fintype.card X ≤ 8 * second.card := by
  have h := (card_le_card hcov).trans (card_union_le first second)
  omega

/-- A discrete tangent to the exponential, stated without division. -/
lemma tangent (k w : ℕ) : k * 2^w + 2^w ≤ w * 2^w + 2^k := by
  by_cases h : k ≤ w
  · rcases h.eq_or_lt with e | lt
    · rw [e]
    · have le := Nat.mul_le_mul_right (2^w) (show k + 1 ≤ w from lt)
      rw [Nat.add_mul, one_mul] at le
      exact le.trans (Nat.le_add_right _ _)
  · have ha : k = w + (k - w) := by omega
    have hb : k - w + 1 ≤ 2^(k - w) := Nat.lt_two_pow_self
    have hc := Nat.mul_le_mul_left (2^w) hb
    conv_lhs => lhs; lhs; rw [ha]
    conv_rhs => rhs; rw [ha, pow_add]
    rw [Nat.add_mul, Nat.mul_comm (k - w)]
    rw [Nat.mul_add, Nat.mul_one] at hc
    omega

variable {A B : Type*} [Fintype A] [Fintype B]
variable (pat : Finset A → Finset B) (cert : Finset B → Finset A)
variable (sound : ∀ x, cert (pat x) ⊆ x)
include sound

/-- A pattern certifying k old coordinates has at most 2^(m-k) preimages. -/
theorem exponential_bound :
    ∑ x, 2^(cert (pat x)).card ≤ (2 : ℕ)^Fintype.card B * 2^Fintype.card A := by
  classical
  have fiber (y : Finset B) :
      ∑ x : Finset A with pat x = y, (2 : ℕ)^(cert y).card ≤ 2^Fintype.card A := by
    have sub (x : Finset A) (h : x ∈ univ.filter (fun x => pat x = y)) : cert y ⊆ x := by
      rw [← (mem_filter.mp h).2]
      exact sound x
    have count : (univ.filter (fun x => pat x = y)).card ≤
        ((univ \ cert y).powerset).card := by
      apply card_le_card_of_injOn (fun x => x \ cert y)
      · intro x _
        apply mem_powerset.mpr
        intro a ha
        exact mem_sdiff.mpr ⟨mem_univ a, (mem_sdiff.mp ha).2⟩
      · intro x hx z hz eq
        dsimp only at eq
        calc
          x = x \ cert y ∪ cert y := (sdiff_union_of_subset (sub x hx)).symm
          _ = z \ cert y ∪ cert y := by rw [eq]
          _ = z := sdiff_union_of_subset (sub z hz)
    rw [sum_const, smul_eq_mul]
    refine (Nat.mul_le_mul_right _ count).trans ?_
    rw [card_powerset, ← pow_add, card_sdiff_add_card_eq_card (subset_univ _), card_univ]
  rw [← sum_fiberwise' univ pat (fun y => (2 : ℕ)^(cert y).card)]
  refine (sum_le_sum (fun y _ => fiber y)).trans ?_
  rw [sum_const, smul_eq_mul, card_univ, Fintype.card_finset]

/-- Under a uniform membership word, w site bits certify at most w
membership bits on average. The encoding can be arbitrary. -/
theorem mean_bound :
    ∑ x, (cert (pat x)).card ≤ 2^Fintype.card A * Fintype.card B := by
  classical
  have h := sum_le_sum (s := univ) (fun x _ =>
    tangent (cert (pat x)).card (Fintype.card B))
  rw [sum_add_distrib, sum_add_distrib, ← sum_mul, sum_const, sum_const,
      card_univ, Fintype.card_finset, smul_eq_mul, smul_eq_mul] at h
  have e := exponential_bound pat cert sound
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^Fintype.card B by positivity)
  rw [mul_comm (2^Fintype.card B)] at e
  rw [mul_assoc]
  exact Nat.le_of_add_le_add_right (h.trans (Nat.add_le_add_left e _))

/-- Each label in D is certified at least a 1/c fraction of the time.
This bounds the total number of distinct labels exposed by these sites. -/
theorem local_bound [DecidableEq A] (D : Finset A) (c : ℕ)
    (mass : ∀ a ∈ D, 2^Fintype.card A ≤
      c * (univ.filter (fun x => a ∈ cert (pat x))).card) :
    D.card ≤ c * Fintype.card B := by
  classical
  let R (a : A) (x : Finset A) := a ∈ cert (pat x)
  have hsum := sum_le_sum mass
  rw [sum_const, smul_eq_mul, ← mul_sum] at hsum
  have swap := sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow
    (s := D) (t := univ) R
  have inc : ∑ x, (D.bipartiteBelow R x).card ≤ ∑ x, (cert (pat x)).card := by
    apply sum_le_sum
    intro x _
    exact card_le_card (fun a ha => ((mem_bipartiteBelow R).mp ha).2)
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^Fintype.card A by positivity)
  refine hsum.trans ?_
  refine (Nat.mul_le_mul_left c (swap.le.trans
    (inc.trans (mean_bound pat cert sound)))).trans ?_
  exact le_of_eq (by ring)

#print axioms pivotal
#print axioms exchange
#print axioms frequent
#print axioms exponential_bound
#print axioms mean_bound
#print axioms local_bound
end NativePatterns
