import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The last map g need not factor over components. In the application it
interleaves their matrix entries in an arbitrary common order. -/
namespace MatrixCollision
open Finset

variable {ι α β : Type*} [DecidableEq ι] [Fintype ι]

def selected (c : ι → α → β) (p : ι → α × α) (b : ι → Bool) : ι → β :=
  fun i => c i (if b i then (p i).1 else (p i).2)

def reply (c : ι → α → β) (g : (ι → β) → ZMod 2) (p : ι → α × α) : ZMod 2 :=
  ∑ b : ι → Bool, g (selected c p b)

theorem cancel (c : ι → α → β) (g : (ι → β) → ZMod 2) (p : ι → α × α)
    (i : ι) (eq : c i (p i).1 = c i (p i).2) : reply c g p = 0 := by
  let flip : (ι → Bool) → ι → Bool := fun b j => if j = i then !(b j) else b j
  unfold reply
  refine sum_ninvolution flip ?_ ?_ (fun b => mem_univ _) ?_
  · intro b
    have he : selected c p b = selected c p (flip b) := by
      funext j
      by_cases h : j = i
      · subst j
        cases hb : b i <;> simp [selected, flip, hb, eq]
      · simp [selected, flip, h]
    rw [he, ← two_mul]
    have hz : (2 : ZMod 2) = 0 := by decide
    rw [hz, zero_mul]
  · intro b _ h
    have he := congrFun h i
    cases hb : b i <;> simp [flip, hb] at he
  · intro b
    funext j
    by_cases h : j = i <;> simp [flip, h]

variable [DecidableEq β] [Fintype β] [Fintype α]

def splitPair (c : α → β) (p : α × α) : ℕ :=
  if c p.1 = c p.2 then 0 else 1

/-- All pairs here are ordered. Equal coordinates never contribute. -/
theorem split_bound (c : α → β) :
    Fintype.card β * (∑ p : α × α, splitPair c p) ≤
      (Fintype.card β - 1) * (Fintype.card α) ^ 2 := by
  let n : β → ℕ := fun y => (univ.filter fun a => c a = y).card
  have ht : ∑ y, n y = Fintype.card α := by
    simpa [n] using (sum_fiberwise univ c (fun _ => (1:ℕ)))
  have cs : (Fintype.card α) ^ 2 ≤ Fintype.card β * ∑ y, n y ^ 2 := by
    simpa [ht] using (sum_mul_sq_le_sq_mul_sq univ (fun _ => (1:ℕ)) n)
  have hcoll : (∑ p : α × α, if c p.2 = c p.1 then (1:ℕ) else 0) = ∑ y, n y ^ 2 := by
    rw [Fintype.sum_prod_type]
    simp only [sum_boole, Nat.cast_id]
    change (∑ a, n (c a)) = _
    rw [← sum_fiberwise univ c (fun a => n (c a))]
    refine sum_congr rfl fun y _ => ?_
    calc
      _ = ∑ _a ∈ univ.filter (fun a => c a = y), n y :=
        sum_congr rfl fun a ha => congrArg n (mem_filter.mp ha).2
      _ = _ := by rw [sum_const, smul_eq_mul, pow_two]
  have part : (∑ p : α × α, splitPair c p) + (∑ y, n y ^ 2) = (Fintype.card α) ^ 2 := by
    rw [← hcoll, ← sum_add_distrib]
    calc
      _ = ∑ _p : α × α, (1:ℕ) := by
        refine sum_congr rfl fun p _ => ?_
        by_cases h : c p.1 = c p.2
        · simp [splitPair, h]
        · simp [splitPair, h, Ne.symm h]
      _ = _ := by simp [Fintype.card_prod, pow_two]
  rw [Nat.sub_mul, one_mul]
  have step := congrArg (fun t => Fintype.card β * t) part
  simp only [Nat.mul_add] at step
  omega

/-- Hit count for m components with D states and at most K colors.
Dividing by K^m and by (D(D-1))^m gives the distinct-pair bound.
No assumption on g, in particular no scalar-product decomposition. -/
theorem hit_count (c : ι → α → β) (g : (ι → β) → ZMod 2) :
    (Fintype.card β) ^ Fintype.card ι *
      (∑ p : ι → α × α, if reply c g p = 0 then 0 else (1:ℕ)) ≤
    ((Fintype.card β - 1) * (Fintype.card α) ^ 2) ^ Fintype.card ι := by
  have h : ∀ p : ι → α × α, (if reply c g p = 0 then 0 else (1:ℕ)) ≤
      ∏ i, splitPair (c i) (p i) := by
    intro p
    split
    · exact Nat.zero_le _
    · rename_i hn
      have hs : ∀ i, c i (p i).1 ≠ c i (p i).2 := fun i he =>
        hn (cancel c g p i he)
      simp [splitPair, hs]
  calc
    _ ≤ (Fintype.card β) ^ Fintype.card ι *
        (∑ p : ι → α × α, ∏ i, splitPair (c i) (p i)) :=
      Nat.mul_le_mul_left _ (sum_le_sum fun p _ => h p)
    _ = ∏ i, Fintype.card β * ∑ p, splitPair (c i) p := by
      rw [prod_mul_distrib, prod_const, card_univ]
      rw [Fintype.prod_sum (fun i (p : α × α) => splitPair (c i) p)]
    _ ≤ ∏ _i : ι, ((Fintype.card β - 1) * (Fintype.card α) ^ 2) :=
      prod_le_prod (fun _ _ => Nat.zero_le _) (fun i _ => split_bound (c i))
    _ = _ := by rw [prod_const, card_univ]

#print axioms cancel
#print axioms hit_count

end MatrixCollision
