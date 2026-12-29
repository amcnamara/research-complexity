import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! A preselected observation tree can interleave direct and simulated
reads with arbitrary branching. Only the accepting leaves need to be
short. This argument does not combine trees chosen from the whole word. -/

namespace Observation

open Finset
open scoped Classical
noncomputable section

inductive Tree (I : Type) where
  | leaf (accept : Bool)
  | ask (i : I) (next : Bool → Tree I)

variable {I X : Type} [Fintype X]

def run (t : Tree I) (x : I → Bool) : Bool :=
  match t with
  | .leaf b => b
  | .ask i k => run (k (x i)) x

def seen (t : Tree I) (x : I → Bool) : Finset I :=
  match t with
  | .leaf _ => ∅
  | .ask i k => insert i (seen (k (x i)) x)

theorem stable (t : Tree I) (x y : I → Bool)
    (same : ∀ i ∈ seen t x, x i = y i) :
    run t x = run t y ∧ seen t x = seen t y := by
  induction t with
  | leaf _ => exact ⟨rfl,rfl⟩
  | ask i k ih =>
    rw [seen] at same
    have e := same i (mem_insert_self _ _)
    have h := ih (x i) (fun j hj => same j (mem_insert_of_mem hj))
    simp only [run, seen, ← e, h.1, h.2, true_and]

variable (read : X → I → Bool) (t : Tree I)

/-- Cylinders in the common input space, so zero mass words can also occur. -/
def cylinder (x : X) (s : Finset I) : Finset X :=
  univ.filter (fun y => ∀ i ∈ s, read x i = read y i)

theorem mem_cylinder {x y : X} {s : Finset I} :
    y ∈ cylinder read x s ↔ ∀ i ∈ s, read x i = read y i := by
  unfold cylinder
  rw [mem_filter, and_iff_right (mem_univ _)]

def cell (x : X) := cylinder read x (seen t (read x))

def yes := univ.filter (fun x => run t (read x) = true)

theorem member (x : X) : x ∈ cell read t x := by
  simp [cell, cylinder]

theorem sameCell {x y : X} (hy : y ∈ cell read t x) :
    cell read t y = cell read t x ∧ run t (read y) = run t (read x) := by
  have h := (mem_filter.mp hy).2
  obtain ⟨eq, s⟩ := stable t _ _ h
  refine ⟨?_,eq.symm⟩
  unfold cell cylinder
  rw [← s]
  ext z
  simp only [mem_filter, mem_univ, true_and]
  exact ⟨fun g i hi => (h i hi).trans (g i hi),
    fun g i hi => (h i hi).symm.trans (g i hi)⟩

theorem fiber {x : X} (hx : x ∈ yes read t) :
    (yes read t).filter (fun y => cell read t y = cell read t x) =
      cell read t x := by
  ext y
  constructor
  · intro h
    rw [← (mem_filter.mp h).2]
    exact member read t y
  · intro h
    obtain ⟨h₁,h₂⟩ := sameCell read t h
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _, h₂.trans (mem_filter.mp hx).2⟩, h₁⟩

theorem decompose (w : X → ℝ) :
    (∑ x ∈ yes read t, w x) =
      ∑ c ∈ (yes read t).image (cell read t), ∑ y ∈ c, w y := by
  have maps : ∀ x ∈ yes read t, cell read t x ∈ (yes read t).image (cell read t) :=
    fun _ hx => mem_image_of_mem _ hx
  rw [← sum_fiberwise_of_maps_to maps w]
  refine sum_congr rfl ?_
  intro c hc
  obtain ⟨x,hx,rfl⟩ := mem_image.mp hc
  rw [fiber read t hx]

/-- For all allowed finite sets and bit values the two laws give matching
masses. No assumption on cost at rejecting words is used. -/
theorem transport (u v : X → ℝ) (allowed : Finset I → Prop)
    (agree : ∀ x s, allowed s →
      (∑ y ∈ cylinder read x s, u y) = ∑ y ∈ cylinder read x s, v y)
    (short : ∀ x, run t (read x) = true → allowed (seen t (read x))) :
    (∑ x ∈ yes read t, u x) = ∑ x ∈ yes read t, v x := by
  rw [decompose read t u, decompose read t v]
  refine sum_congr rfl ?_
  intro c hc
  obtain ⟨x,hx,rfl⟩ := mem_image.mp hc
  exact agree x _ (short x (mem_filter.mp hx).2)

#print axioms stable
#print axioms sameCell
#print axioms fiber
#print axioms decompose
#print axioms transport
end
end Observation

/-! Linear equations on bits. The row set R j records the ones of a
binary row. Its parity is expressed by multiplying signs. -/
namespace Address

open Finset
open scoped Classical
noncomputable section
variable {I J : Type} [DecidableEq I]

def sign (b : Bool) : ℝ := if b then -1 else 1
def char (y : I → Bool) (s : Finset I) : ℝ := ∏ i ∈ s, sign (y i)
def factor (i : I) (s : Finset I) : ℝ := if i ∈ s then -1 else 1
def flip (i : I) (y : I → Bool) : I → Bool :=
  fun j => if i = j then !(y j) else y j

theorem toggle (i : I) (y : I → Bool) (s : Finset I) :
    char (flip i y) s = factor i s * char y s := by
  unfold char factor
  by_cases hi : i ∈ s
  · have e : (∏ j ∈ s.erase i, sign (flip i y j)) = ∏ j ∈ s.erase i, sign (y j) := by
      exact prod_congr rfl fun j hj => by simp [flip, Ne.symm (mem_erase.mp hj).1]
    rw [if_pos hi, ← mul_prod_erase s _ hi, ← mul_prod_erase s (fun j => sign (y j)) hi, e]
    cases h : y i <;> simp [flip, sign, h]
  · rw [if_neg hi, one_mul]
    exact prod_congr rfl fun j hj => by
      have ne : i ≠ j := fun e => hi (e ▸ hj)
      simp [flip, ne]

/-- No nonempty combination of rows is supported inside s. -/
def full (R : J → Finset I) (s : Finset I) : Prop :=
  ∀ U : Finset J, U ≠ ∅ → ∃ i ∉ s, (∏ j ∈ U, factor i (R j)) = -1

variable [Fintype I]
abbrev block (x : I → Bool) (s : Finset I) := Observation.cylinder id x s

theorem pair (x : I → Bool) (s : Finset I) (i : I) (hi : i ∉ s)
    (f : (I → Bool) → ℝ) (neg : ∀ y, f (flip i y) = -f y) :
    ∑ y ∈ block x s, f y = 0 := by
  apply sum_involution (fun y _ => flip i y)
  · exact fun y _ => by rw [neg, add_neg_cancel]
  · intro y _ _ h
    have p := congrFun h i
    cases e : y i <;> simp [flip, e] at p
  · intro y hy
    refine (Observation.mem_cylinder id).mpr ?_
    intro j hj
    have ne : i ≠ j := fun e => hi (e ▸ hj)
    change x j = flip i y j
    simpa [flip, ne] using (Observation.mem_cylinder id).mp hy j hj
  · intro y _
    funext j
    by_cases h : i = j <;> simp [flip,h]

theorem zero_combo (R : J → Finset I) (v : J → Bool)
    (x : I → Bool) (s t : Finset I) (rank : full R (s ∪ t))
    (U : Finset J) (ne : U ≠ ∅) :
    (∑ y ∈ block x s,
      (∏ j ∈ U, (sign (v j) * char y (R j))) * char y t) = 0 := by
  obtain ⟨i,hi,odd⟩ := rank U ne
  rw [mem_union, not_or] at hi
  refine pair x s i hi.1 _ fun y => ?_
  have p : (∏ j ∈ U, sign (v j) * char (flip i y) (R j)) =
      (∏ j ∈ U, factor i (R j)) * ∏ j ∈ U, sign (v j) * char y (R j) := by
    rw [← prod_mul_distrib]
    exact prod_congr rfl fun j _ => by rw [toggle]; ring
  rw [p,odd,toggle,show factor i t = 1 by simp [factor,hi.2]]
  ring

variable [Fintype J]

def weight (R : J → Finset I) (v : J → Bool) (y : I → Bool) : ℝ :=
  ∏ j, (1 + sign (v j) * char y (R j))

theorem on_block (R : J → Finset I) (v : J → Bool)
    (x : I → Bool) (s t : Finset I) (rank : full R (s ∪ t)) :
    (∑ y ∈ block x s, weight R v y * char y t) =
      ∑ y ∈ block x s, char y t := by
  simp_rw [weight, prod_one_add, sum_mul]
  rw [sum_comm, sum_eq_single ∅]
  · simp
  · exact fun U _ ne => zero_combo R v x s t rank U ne
  · simp

theorem mass (R : J → Finset I) (v : J → Bool)
    (x : I → Bool) (s : Finset I) (rank : full R s) :
    (∑ y ∈ block x s, weight R v y) = (block x s).card := by
  simpa [char] using on_block R v x s ∅ (by simpa using rank)

omit [DecidableEq I] [Fintype I] in
theorem value (R : J → Finset I) (v : J → Bool) (y : I → Bool) :
    weight R v y = if ∀ j, char y (R j) = sign (v j)
      then 2 ^ Fintype.card J else 0 := by
  unfold weight
  split
  · next h =>
    have q (j : J) : 1 + sign (v j) * char y (R j) = 2 := by
      rw [h]
      cases v j <;> norm_num [sign]
    simp [q]
  · next h =>
    obtain ⟨j,hj⟩ := not_forall.mp h
    have sq : char y (R j) * char y (R j) = 1 := by
      unfold char
      rw [← prod_mul_distrib]
      have b (i : I) : sign (y i) * sign (y i) = 1 := by
        cases y i <;> norm_num [sign]
      simp [b]
    refine prod_eq_zero (mem_univ j) ?_
    have e : (char y (R j) - sign (v j)) * (char y (R j) + sign (v j)) = 0 := by
      rw [mul_add, sub_mul, sub_mul, sq]
      cases v j <;> simp [sign]
      ring
    have z := (mul_eq_zero.mp e).resolve_left (sub_ne_zero.mpr hj)
    rw [eq_neg_of_add_eq_zero_left z]
    cases v j <;> norm_num [sign]

def law (R : J → Finset I) (v : J → Bool) (y : I → Bool) :=
  weight R v y / (Fintype.card (I → Bool) : ℝ)

theorem nonnegative (R : J → Finset I) (v : J → Bool) (y : I → Bool) :
    0 ≤ law R v y := by
  unfold law
  rw [value]
  apply div_nonneg _ (Nat.cast_nonneg _)
  split
  · exact pow_nonneg (by norm_num) _
  · exact le_rfl

theorem empty (x : I → Bool) : block x ∅ = univ := by
  ext y
  rw [Observation.mem_cylinder]
  simp

theorem normal (R : J → Finset I) (v : J → Bool) (rank : full R ∅) :
    ∑ y, law R v y = 1 := by
  let x : I → Bool := fun _ => false
  have h := mass R v x ∅ rank
  rw [empty, card_univ] at h
  unfold law
  simp_rw [div_eq_mul_inv]
  rw [← sum_mul, ← div_eq_mul_inv, h]
  exact div_self (Nat.cast_ne_zero.mpr Fintype.card_ne_zero)

theorem low (R : J → Finset I) (v : J → Bool) (t : Finset I)
    (ne : t ≠ ∅) (rank : full R t) :
    (∑ y, law R v y * char y t) = 0 := by
  let x : I → Bool := fun _ => false
  have h := on_block R v x ∅ t (by simpa using rank)
  obtain ⟨i,hi⟩ := nonempty_iff_ne_empty.mpr ne
  have z := pair x ∅ i (by simp) (fun y => char y t) fun y => by
    dsimp only
    rw [toggle]
    simp [factor, hi]
  rw [z, empty] at h
  simp_rw [law, div_mul_eq_mul_div]
  simp_rw [div_eq_mul_inv]
  rw [← sum_mul, h, zero_mul]

theorem replay (R : J → Finset I) (v u : J → Bool) (t : Observation.Tree I)
    (short : ∀ y, Observation.run t y = true → full R (Observation.seen t y)) :
    (∑ x ∈ Observation.yes id t, law R v x) =
      ∑ x ∈ Observation.yes id t, law R u x := by
  refine Observation.transport id t _ _ (full R) ?_ short
  intro x s rank
  unfold law
  simp_rw [div_eq_mul_inv]
  rw [← sum_mul, ← sum_mul, mass R v x s rank, mass R u x s rank]

#print axioms toggle
#print axioms pair
#print axioms zero_combo
#print axioms on_block
#print axioms mass
#print axioms value
#print axioms nonnegative
#print axioms normal
#print axioms low
#print axioms replay
end
end Address
