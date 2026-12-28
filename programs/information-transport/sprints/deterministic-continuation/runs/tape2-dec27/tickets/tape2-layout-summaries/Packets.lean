import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Packet
open Finset

variable {I J K V : Type} [DecidableEq I]

def mix (left : Finset I) (x y : I → Bool) : I → Bool :=
  fun i => if i ∈ left then x i else y i

/-- A test only depends on the coordinates of its own part. -/
def Local (s : Finset I) (p : (I → Bool) → Prop) : Prop :=
  ∀ x y, (∀ i ∈ s, x i = y i) → p x → p y

/-- The tests may include both local tape visits and packet sums.
    Keep all bits from parts crossing the split. -/
theorem preserve (left seam : Finset I) (region : J → Finset I)
    (test : J → (I → Bool) → Prop) (loc : ∀ j, Local (region j) (test j))
    (split : ∀ j, region j ⊆ left ∨ Disjoint (region j) left ∨ region j ⊆ seam)
    (x y : I → Bool) (hx : ∀ j, test j x) (hy : ∀ j, test j y)
    (agree : ∀ i ∈ seam, x i = y i) :
    (∀ j, test j (mix left x y)) ∧ ∀ i ∈ seam, mix left x y i = x i := by
  have same : ∀ i ∈ seam, mix left x y i = x i := by
    intro i hi
    by_cases h : i ∈ left
    · simp [mix, h]
    · simp [mix, h, agree i hi]
  refine ⟨?_, same⟩
  intro j
  rcases split j with h | h | h
  · exact loc j x _ (fun i hi => by simp [mix, h hi]) (hx j)
  · exact loc j y _ (fun i hi => by
      have hn : i ∉ left := fun hil => disjoint_left.mp h hi hil
      simp [mix, hn]) (hy j)
  · exact loc j x _ (fun i hi => (same i (h hi)).symm) (hx j)

/-- A hit pair determines two donors uniquely after splicing.
    The mixed word need only be in the box. -/
theorem square (hits box : Finset (I → Bool)) (left : Finset I)
    (ld : ∀ x ∈ hits, ∀ y ∈ hits, (∀ i ∈ left, x i = y i) → x = y)
    (rd : ∀ x ∈ hits, ∀ y ∈ hits, (∀ i ∉ left, x i = y i) → x = y)
    (ok : ∀ x ∈ hits, ∀ y ∈ hits, mix left x y ∈ box) :
    hits.card ^ 2 ≤ box.card := by
  let enc : ↥hits × ↥hits → ↥box :=
    fun p => ⟨mix left p.1.val p.2.val, ok _ p.1.property _ p.2.property⟩
  have inj : Function.Injective enc := by
    intro p q eq
    have h : ∀ i, mix left p.1.val p.2.val i = mix left q.1.val q.2.val i :=
      fun i => congrArg (fun v => v.val i) eq
    apply Prod.ext
    · exact Subtype.ext (ld _ p.1.property _ q.1.property fun i hi => by
        simpa only [mix, if_pos hi] using h i)
    · exact Subtype.ext (rd _ p.2.property _ q.2.property fun i hi => by
        simpa only [mix, if_neg hi] using h i)
  simpa only [Fintype.card_prod, Fintype.card_coe, pow_two] using
    Fintype.card_le_of_injective enc inj

/-- Within a summary class only one table is needed. Its small boxes
    need not be disjoint. The scale a bounds the square root of box size. -/
theorem testSize {X : Type} [DecidableEq X] (cases : Finset J) (boxes : J → Finset K)
    (hits : J → K → Finset X) (a r : ℕ)
    (budget : ∀ j ∈ cases, (boxes j).card ≤ r)
    (sq : ∀ j ∈ cases, ∀ k ∈ boxes j, (hits j k).card ^ 2 ≤ a ^ 2) :
    (cases.biUnion fun j => (boxes j).biUnion (hits j)).card ≤ cases.card * (r * a) := by
  classical
  refine card_biUnion_le.trans ?_
  calc
    _ ≤ ∑ _ ∈ cases, r * a := by
      refine sum_le_sum fun j hj => card_biUnion_le.trans ?_
      calc
        _ ≤ ∑ _ ∈ boxes j, a := by
          refine sum_le_sum fun k hk => ?_
          by_contra! h
          exact (Nat.not_le_of_lt (Nat.pow_lt_pow_left h (by decide : 2 ≠ 0))) (sq j hj k hk)
        _ = (boxes j).card * a := by simp
        _ ≤ r * a := Nat.mul_le_mul_right _ (budget j hj)
    _ = _ := by simp

/-- Arbitrary local names can test membership in a public list using
    one index or a sentinel from each party. Each name decodes its
    packet only when decoding succeeds. -/
theorem listProtocol (targets : Finset (J → V)) (name : J → V → K)
    (read : J → K → Option V)
    (sound : ∀ j v w, read j (name j v) = some w → v = w)
    (complete : ∀ x ∈ targets, ∀ j, read j (name j (x j)) = some (x j))
    (x : J → V) :
    (∃ y ∈ targets, ∀ j, read j (name j (x j)) = some (y j)) ↔ x ∈ targets := by
  constructor
  · rintro ⟨y, hy, h⟩
    have e : x = y := funext fun j => sound j _ _ (h j)
    exact e.symm ▸ hy
  · exact fun h => ⟨x, h, complete x h⟩

#print axioms preserve
#print axioms square
#print axioms testSize
#print axioms listProtocol
end Packet
